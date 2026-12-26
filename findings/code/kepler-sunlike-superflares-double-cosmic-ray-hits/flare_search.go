// lcsearch: run the published superflare light-curve search (Vasilyev et al. 2022, 2024)
// on Kepler long-cadence light curves, on the curves as they are and on the same curves upside down.
package main

import (
	"bufio"
	"encoding/binary"
	"flag"
	"fmt"
	"io"
	"math"
	"net/http"
	"os"
	"path"
	"sort"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const base = "https://stpubdata.s3.us-east-1.amazonaws.com/"
const M = 15          // running mean width in cadences
const NS = 64         // snippet length
const PRE = 24        // cadences kept before the first point
const qmask = 1130799 // lightkurve default Kepler bitmask

type Event struct {
	Kic                          int32
	Quarter, Channel             int16
	Sign                         int16
	Npts                         int16
	Cad0, Cadpk                  int32
	Pair                         int32 // cadence of the first of the two highest consecutive points
	T0                           float64
	Sigma, Med, Peak, Ed, Dur    float32
	Seglen                       int32
	Res, Raw, Sap, Bkg, C1, C2   [NS]float32
	Q                            [NS]int32
}

type Quart struct {
	Kic              int32
	Quarter, Channel int16
	Nsearch          int32
	Sigma, Med, Rvar float32
	Crowd, Flfrc     float32
	Cdpp3, Cdpp6     float32
	Np, Nm           int16
	Skew             float32
}

type col struct{ off, typ int }

func parseHdr(b []byte, off int) (map[string]string, int) {
	h := map[string]string{}
	for {
		if off+2880 > len(b) {
			return h, -1
		}
		blk := b[off : off+2880]
		off += 2880
		for i := 0; i < 36; i++ {
			c := string(blk[i*80 : i*80+80])
			k := strings.TrimSpace(c[:8])
			if k == "END" {
				return h, off
			}
			if len(c) > 10 && c[8] == '=' {
				v := c[10:]
				vt := strings.TrimSpace(v)
				if strings.HasPrefix(vt, "'") {
					e := strings.Index(vt[1:], "'")
					if e >= 0 {
						vt = strings.TrimSpace(vt[1 : 1+e])
					}
				} else if j := strings.Index(vt, "/"); j >= 0 {
					vt = strings.TrimSpace(vt[:j])
				}
				h[k] = vt
			}
		}
	}
}

func atoi(s string) int { v, _ := strconv.Atoi(strings.TrimSpace(s)); return v }
func atof(s string) float64 {
	v, e := strconv.ParseFloat(strings.TrimSpace(s), 64)
	if e != nil {
		return math.NaN()
	}
	return v
}

type LC struct {
	kic, quarter, channel int
	crowd, flfrc          float64
	cdpp3, cdpp6          float64
	t                     []float64
	cad                   []int32
	pdc, sap, bkg         []float32
	c1, c2                []float32
	q                     []int32
}

func parseLC(b []byte) (*LC, error) {
	h0, off := parseHdr(b, 0)
	if off < 0 {
		return nil, fmt.Errorf("short primary")
	}
	h1, off := parseHdr(b, off)
	if off < 0 {
		return nil, fmt.Errorf("short ext")
	}
	n1, n2, nf := atoi(h1["NAXIS1"]), atoi(h1["NAXIS2"]), atoi(h1["TFIELDS"])
	if len(b) < off+n1*n2 {
		return nil, fmt.Errorf("truncated")
	}
	cols := map[string]col{}
	o := 0
	for i := 1; i <= nf; i++ {
		f := h1[fmt.Sprintf("TFORM%d", i)]
		sz := map[byte]int{'D': 8, 'E': 4, 'J': 4, 'K': 8, 'I': 2, 'B': 1, 'L': 1}[f[len(f)-1]]
		cols[h1[fmt.Sprintf("TTYPE%d", i)]] = col{o, int(f[len(f)-1])}
		o += sz
	}
	lc := &LC{kic: atoi(h0["KEPLERID"]), quarter: atoi(h0["QUARTER"]), channel: atoi(h0["CHANNEL"]),
		crowd: atof(h1["CROWDSAP"]), flfrc: atof(h1["FLFRCSAP"]), cdpp3: atof(h1["CDPP3_0"]), cdpp6: atof(h1["CDPP6_0"])}
	d := b[off : off+n1*n2]
	f8 := func(name string) []float64 {
		c := cols[name]
		r := make([]float64, n2)
		for i := range r {
			p := i*n1 + c.off
			if c.typ == 'D' {
				r[i] = math.Float64frombits(binary.BigEndian.Uint64(d[p:]))
			} else {
				r[i] = float64(math.Float32frombits(binary.BigEndian.Uint32(d[p:])))
			}
		}
		return r
	}
	f4 := func(name string) []float32 {
		c := cols[name]
		r := make([]float32, n2)
		for i := range r {
			p := i*n1 + c.off
			if c.typ == 'D' {
				r[i] = float32(math.Float64frombits(binary.BigEndian.Uint64(d[p:])))
			} else {
				r[i] = math.Float32frombits(binary.BigEndian.Uint32(d[p:]))
			}
		}
		return r
	}
	i4 := func(name string) []int32 {
		c := cols[name]
		r := make([]int32, n2)
		for i := range r {
			r[i] = int32(binary.BigEndian.Uint32(d[i*n1+c.off:]))
		}
		return r
	}
	lc.t = f8("TIME")
	lc.cad = i4("CADENCENO")
	lc.pdc = f4("PDCSAP_FLUX")
	lc.sap = f4("SAP_FLUX")
	lc.bkg = f4("SAP_BKG")
	lc.q = i4("SAP_QUALITY")
	m1, m2 := f8("MOM_CENTR1"), f8("MOM_CENTR2")
	p1, p2 := f8("POS_CORR1"), f8("POS_CORR2")
	lc.c1 = make([]float32, n2)
	lc.c2 = make([]float32, n2)
	for i := range lc.c1 {
		lc.c1[i] = float32(m1[i] - p1[i])
		lc.c2[i] = float32(m2[i] - p2[i])
	}
	return lc, nil
}

func median(x []float64) float64 {
	if len(x) == 0 {
		return math.NaN()
	}
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	n := len(y)
	if n%2 == 1 {
		return y[n/2]
	}
	return 0.5 * (y[n/2-1] + y[n/2])
}

// centred running mean of width M inside one contiguous piece; ends use partial windows and are dropped later
func runmean(f []float64) []float64 {
	n := len(f)
	c := make([]float64, n+1)
	for i, v := range f {
		c[i+1] = c[i] + v
	}
	r := make([]float64, n)
	h := M / 2
	for i := range r {
		a, b := i-h, i+h+1
		if a < 0 {
			a = 0
		}
		if b > n {
			b = n
		}
		r[i] = (c[b] - c[a]) / float64(b-a)
	}
	return r
}

// centred running median of width M
func runmed(f []float64) []float64 {
	n := len(f)
	r := make([]float64, n)
	h := M / 2
	var w [M]float64
	for i := range r {
		a, b := i-h, i+h+1
		if a < 0 {
			a = 0
		}
		if b > n {
			b = n
		}
		y := w[:b-a]
		copy(y, f[a:b])
		for p := 1; p < len(y); p++ {
			v := y[p]
			q := p - 1
			for q >= 0 && y[q] > v {
				y[q+1] = y[q]
				q--
			}
			y[q+1] = v
		}
		if len(y)%2 == 1 {
			r[i] = y[len(y)/2]
		} else {
			r[i] = 0.5 * (y[len(y)/2-1] + y[len(y)/2])
		}
	}
	return r
}

// running mean that skips masked points; falls back to med where a window has fewer than 5 points left
func runmeanmask(f []float64, bad []bool, med []float64) []float64 {
	n := len(f)
	c := make([]float64, n+1)
	m := make([]int, n+1)
	for i, v := range f {
		c[i+1], m[i+1] = c[i], m[i]
		if !bad[i] {
			c[i+1] += v
			m[i+1]++
		}
	}
	r := make([]float64, n)
	h := M / 2
	for i := range r {
		a, b := i-h, i+h+1
		if a < 0 {
			a = 0
		}
		if b > n {
			b = n
		}
		if m[b]-m[a] >= 5 {
			r[i] = (c[b] - c[a]) / float64(m[b]-m[a])
		} else {
			r[i] = med[i]
		}
	}
	return r
}

// trimmed standard deviation: the lowest 1% and the highest 1% are left out
func trimstd(x []float64) float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	k := len(y) / 100
	y = y[k : len(y)-k]
	m, s := 0.0, 0.0
	for _, v := range y {
		m += v
	}
	m /= float64(len(y))
	for _, v := range y {
		s += (v - m) * (v - m)
	}
	return math.Sqrt(s / float64(len(y)-1))
}

type seg struct{ a, b int } // [a,b) in the list of good points

type det struct {
	i0, n, pk, pair int // first good-point index above 5 sigma, run length, highest point, first of the best pair
	ed, dur, peak   float64
}

// search runs the published recipe on normalised flux f (good points only) and returns residuals, sigma and events
func search(t []float64, cad []int32, f []float64, segs []seg, two bool) (res []float64, sigma float64, use []bool, ev []det) {
	n := len(f)
	res = make([]float64, n)
	use = make([]bool, n)
	g := append([]float64(nil), f...)
	mean := make([]float64, n)
	collect := func() []float64 {
		var x []float64
		for i := range res {
			if use[i] {
				x = append(x, res[i])
			}
		}
		return x
	}
	for _, s := range segs {
		for i := s.a + M; i < s.b-M; i++ {
			use[i] = true
		}
	}
	bad := make([]bool, n)
	mmed := make([]float64, n)
	for pass := 0; pass < 2; pass++ {
		for _, s := range segs {
			if !two {
				copy(mean[s.a:s.b], runmean(g[s.a:s.b]))
			} else if pass == 0 {
				copy(mmed[s.a:s.b], runmed(f[s.a:s.b]))
				copy(mean[s.a:s.b], mmed[s.a:s.b])
			} else {
				copy(mean[s.a:s.b], runmeanmask(f[s.a:s.b], bad[s.a:s.b], mmed[s.a:s.b]))
			}
		}
		for i := range res {
			res[i] = f[i] - mean[i]
		}
		x := collect()
		if len(x) < 100 {
			return res, math.NaN(), use, nil
		}
		sigma = trimstd(x)
		if pass == 0 {
			for i := range g {
				if res[i] > 2.5*sigma {
					g[i] = mean[i]
				}
				bad[i] = math.Abs(res[i]) > 2.5*sigma
			}
		}
	}
	for _, s := range segs {
		for i := s.a; i < s.b; i++ {
			if !use[i] || res[i] <= 5*sigma {
				continue
			}
			j := i
			for j+1 < s.b && use[j+1] && res[j+1] > 5*sigma && cad[j+1] == cad[j]+1 {
				j++
			}
			if j > i {
				// no data gap within 1.5 h before the first and after the last point
				ok := i-3 >= s.a && j+3 < s.b && cad[i]-cad[i-3] == 3 && cad[j+3]-cad[j] == 3
				if ok {
					e := det{i0: i, n: j - i + 1, pk: i, pair: i}
					best := -1.0
					for k := i; k <= j; k++ {
						if res[k] > res[e.pk] {
							e.pk = k
						}
						if k < j && res[k]+res[k+1] > best {
							best = res[k] + res[k+1]
							e.pair = k
						}
					}
					e.peak = res[e.pk]
					// integrate from the first point to where the decay crosses one sigma
					k := j
					for k+1 < s.b && res[k+1] > sigma {
						k++
					}
					dt := 0.0204335
					sum := 0.0
					for m := i; m <= k; m++ {
						sum += res[m]
					}
					e.ed = sum * dt * 86400
					frac := 0.0
					if k+1 < s.b && res[k] > res[k+1] {
						frac = (res[k] - sigma) / (res[k] - res[k+1])
					}
					e.dur = (float64(k-i) + frac) * dt
					ev = append(ev, e)
				}
			}
			i = j
		}
	}
	return
}

func process(lc *LC) (Quart, []Event) {
	n := len(lc.t)
	var idx []int
	for i := 0; i < n; i++ {
		if lc.q[i]&qmask == 0 && !math.IsNaN(float64(lc.pdc[i])) && !math.IsNaN(lc.t[i]) {
			idx = append(idx, i)
		}
	}
	qr := Quart{Kic: int32(lc.kic), Quarter: int16(lc.quarter), Channel: int16(lc.channel), Crowd: float32(lc.crowd), Flfrc: float32(lc.flfrc), Cdpp3: float32(lc.cdpp3), Cdpp6: float32(lc.cdpp6), Sigma: float32(math.NaN())}
	if len(idx) < 200 {
		return qr, nil
	}
	t := make([]float64, len(idx))
	cad := make([]int32, len(idx))
	f := make([]float64, len(idx))
	for j, i := range idx {
		t[j] = lc.t[i]
		cad[j] = lc.cad[i]
		f[j] = float64(lc.pdc[i])
	}
	med := median(f)
	if !(med > 0) {
		return qr, nil
	}
	for j := range f {
		f[j] /= med
	}
	var segs []seg
	a := 0
	for j := 1; j <= len(f); j++ {
		if j == len(f) || cad[j]-cad[j-1] > 4 { // gap longer than about 2 h
			if j-a > 2*M+10 {
				segs = append(segs, seg{a, j})
			}
			a = j
		}
	}
	s := append([]float64(nil), f...)
	sort.Float64s(s)
	qr.Rvar = float32(s[int(0.95*float64(len(s)))] - s[int(0.05*float64(len(s)))])
	qr.Med = float32(med)
	var out []Event
	smed := func() float64 {
		var y []float64
		for _, i := range idx {
			y = append(y, float64(lc.sap[i]))
		}
		return median(y)
	}()
	pos := map[int32]int{}
	for i := range lc.cad {
		pos[lc.cad[i]] = i
	}
	// code 1: the published recipe (only upward outliers are kept out of the running mean)
	// code 2 / -2: outliers on both sides are left out of the running mean, on the curve as it is / upside down
	for _, code := range []int{1, 2, -2} {
		sign := 1.0
		if code < 0 {
			sign = -1
		}
		g := make([]float64, len(f))
		for j := range f {
			g[j] = sign * f[j]
		}
		res, sig, use, ev := search(t, cad, g, segs, code != 1)
		if code == 1 {
			qr.Sigma = float32(sig)
			ns := 0
			sk := 0.0
			for j := range use {
				if use[j] {
					ns++
					if math.Abs(res[j]) < 5*sig {
						sk += math.Pow(res[j]/sig, 3)
					}
				}
			}
			qr.Nsearch = int32(ns)
			qr.Skew = float32(sk / float64(ns))
		}
		for _, e := range ev {
			x := Event{Kic: int32(lc.kic), Quarter: int16(lc.quarter), Channel: int16(lc.channel), Sign: int16(code), Npts: int16(e.n),
				Cad0: cad[e.i0], Cadpk: cad[e.pk], Pair: cad[e.pair], T0: t[e.i0], Sigma: float32(sig), Med: float32(med), Peak: float32(e.peak), Ed: float32(e.ed), Dur: float32(e.dur)}
			for _, sg := range segs {
				if e.i0 >= sg.a && e.i0 < sg.b {
					x.Seglen = int32(sg.b - sg.a)
				}
			}
			nan := float32(math.NaN())
			for k := 0; k < NS; k++ {
				x.Res[k], x.Raw[k], x.Sap[k], x.Bkg[k], x.C1[k], x.C2[k], x.Q[k] = nan, nan, nan, nan, nan, nan, -1
				if i, ok := pos[x.Cad0-PRE+int32(k)]; ok {
					x.Raw[k] = float32(float64(lc.pdc[i])/med - 1)
					x.Sap[k] = float32(float64(lc.sap[i])/smed - 1)
					x.Bkg[k] = lc.bkg[i]
					x.C1[k] = lc.c1[i]
					x.C2[k] = lc.c2[i]
					x.Q[k] = lc.q[i]
				}
			}
			for j := e.i0 - PRE; j < e.i0-PRE+NS+8; j++ {
				if j < 0 || j >= len(cad) {
					continue
				}
				k := cad[j] - (x.Cad0 - PRE)
				if k >= 0 && k < NS {
					x.Res[k] = float32(res[j])
				}
			}
			out = append(out, x)
			if code == 1 {
				qr.Np++
			} else if code < 0 {
				qr.Nm++
			}
		}
	}
	return qr, out
}

func main() {
	list := flag.String("list", "", "file with one S3 key per line")
	outp := flag.String("out", "out", "output prefix")
	nw := flag.Int("n", 96, "download workers")
	flag.Parse()
	fh, err := os.Open(*list)
	if err != nil {
		panic(err)
	}
	var keys []string
	sc := bufio.NewScanner(fh)
	for sc.Scan() {
		if s := strings.TrimSpace(sc.Text()); s != "" {
			keys = append(keys, s)
		}
	}
	tr := &http.Transport{Proxy: http.ProxyFromEnvironment, MaxIdleConns: 1000, MaxIdleConnsPerHost: 1000, MaxConnsPerHost: 1000, IdleConnTimeout: 90 * time.Second, DisableCompression: true}
	cl := &http.Client{Transport: tr, Timeout: 90 * time.Second}
	jobs := make(chan string, 4096)
	type resu struct {
		q Quart
		e []Event
	}
	resc := make(chan resu, 4096)
	var nbytes, nfail, ndone int64
	failc := make(chan string, 100000)
	var wg sync.WaitGroup
	for w := 0; w < *nw; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for k := range jobs {
				var b []byte
				ok := false
				for try := 0; try < 6; try++ {
					r, err := cl.Get(base + k)
					if err == nil {
						b, err = io.ReadAll(r.Body)
						r.Body.Close()
						if err == nil && r.StatusCode == 200 {
							ok = true
							break
						}
						if r.StatusCode == 404 {
							break
						}
					}
					time.Sleep(time.Duration(200*(1<<try)) * time.Millisecond)
				}
				if !ok {
					atomic.AddInt64(&nfail, 1)
					failc <- k
					continue
				}
				atomic.AddInt64(&nbytes, int64(len(b)))
				lc, err := parseLC(b)
				if err != nil {
					atomic.AddInt64(&nfail, 1)
					failc <- k + " parse " + err.Error()
					continue
				}
				q, e := process(lc)
				resc <- resu{q, e}
				atomic.AddInt64(&ndone, 1)
			}
		}()
	}
	t0 := time.Now()
	go func() {
		for _, k := range keys {
			jobs <- k
		}
		close(jobs)
		wg.Wait()
		close(resc)
		close(failc)
	}()
	fe, _ := os.Create(*outp + ".ev")
	fq, _ := os.Create(*outp + ".qt")
	we, wq := bufio.NewWriterSize(fe, 1<<20), bufio.NewWriterSize(fq, 1<<20)
	nev := 0
	last := time.Now()
	for r := range resc {
		binary.Write(wq, binary.LittleEndian, r.q)
		for i := range r.e {
			binary.Write(we, binary.LittleEndian, r.e[i])
			nev++
		}
		if time.Since(last) > 15*time.Second {
			last = time.Now()
			el := time.Since(t0).Seconds()
			fmt.Printf("%s %d/%d files %d ev %.0f MB/s %.0f files/s fail %d\n", path.Base(*outp), ndone, len(keys), nev, float64(nbytes)/1e6/el, float64(ndone)/el, nfail)
			we.Flush()
			wq.Flush()
		}
	}
	we.Flush()
	wq.Flush()
	fe.Close()
	fq.Close()
	ff, _ := os.Create(*outp + ".fail")
	for k := range failc {
		fmt.Fprintln(ff, k)
	}
	ff.Close()
	el := time.Since(t0).Seconds()
	fmt.Printf("DONE %s %d files %d ev %.0f MB %.0f s fail %d\n", *outp, ndone, nev, float64(nbytes)/1e6, el, nfail)
}
