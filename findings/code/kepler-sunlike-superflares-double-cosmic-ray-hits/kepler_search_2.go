// Kepler 30-minute flare search with real flare shapes. Written from scratch for round 2: shares no code with the first Kepler search.
// One pass gives candidate events (right way up and upside down) and, on request, planted flares.
package main

import (
	"bufio"
	"encoding/binary"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand"
	"net/http"
	"os"
	"sort"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const cad = 29.4244                                                                                         // minutes
const qbad = 1 | 2 | 4 | 8 | 16 | 32 | 64 | 256 | 512 | 2048 | 4096 | 8192 | 16384 | 32768 | 65536 | 131072 // cosmic-ray and sudden-jump flags are kept
const SN = 72                                                                                               // snippet length
const PRE = 28

var widths = []float64{8, 8, 20, 20, 45, 45, 100} // half-peak width in minutes
var phases = []float64{.25, .75, .25, .75, .25, .75, .5}

func url(f string) string { return "https://stpubdata.s3.us-east-1.amazonaws.com/" + f }

func dav(x float64) float64 {
	if x < -1 {
		return 0
	}
	if x <= 0 {
		return 1 + 1.941*x - .175*x*x - 2.246*x*x*x - 1.125*x*x*x*x
	}
	return .689*math.Exp(-1.6*x) + .303*math.Exp(-.2783*x)
}

// flare averaged over each reading; peak at reading p0 (fractional), n readings
func shape(t12, p0 float64, n int) []float64 {
	r := make([]float64, n)
	for i := range r {
		for k := 0; k < 60; k++ {
			r[i] += dav((float64(i)+(float64(k)+.5)/60-p0)*cad/t12) / 60
		}
	}
	return r
}

type hdr map[string]string

func parseHdr(b []byte, off int) (hdr, int) {
	h := hdr{}
	for off+2880 <= len(b) {
		for i := 0; i < 36; i++ {
			c := string(b[off+i*80 : off+i*80+80])
			k := strings.TrimSpace(c[:8])
			if k == "END" {
				return h, off + 2880
			}
			if c[8] == '=' {
				v := strings.TrimSpace(c[10:])
				if strings.HasPrefix(v, "'") {
					if e := strings.Index(v[1:], "'"); e >= 0 {
						v = strings.TrimSpace(v[1 : 1+e])
					}
				} else if j := strings.Index(v, "/"); j >= 0 {
					v = strings.TrimSpace(v[:j])
				}
				h[k] = v
			}
		}
		off += 2880
	}
	return h, -1
}
func atoi(s string) int { v, _ := strconv.Atoi(s); return v }
func atof(s string) float64 {
	v, e := strconv.ParseFloat(s, 64)
	if e != nil {
		return math.NaN()
	}
	return v
}

type LC struct {
	name                string
	tic                 int64
	sector              int
	crowd               float64
	t, f, s, bg, c1, c2 []float64 // on a gap-free grid of readings; NaN where missing
	q                   []int32
	cad0                int32
}

func parse(b []byte, name string) (*LC, error) {
	h0, off := parseHdr(b, 0)
	if off < 0 {
		return nil, fmt.Errorf("short")
	}
	h, off := parseHdr(b, off)
	if off < 0 {
		return nil, fmt.Errorf("short")
	}
	n1, n2, nf := atoi(h["NAXIS1"]), atoi(h["NAXIS2"]), atoi(h["TFIELDS"])
	if n2 < 100 || len(b) < off+n1*n2 {
		return nil, fmt.Errorf("truncated")
	}
	co, ct := map[string]int{}, map[string]byte{}
	o := 0
	for i := 1; i <= nf; i++ {
		tf := h["TFORM"+strconv.Itoa(i)]
		k := tf[len(tf)-1]
		co[h["TTYPE"+strconv.Itoa(i)]] = o
		ct[h["TTYPE"+strconv.Itoa(i)]] = k
		o += map[byte]int{'D': 8, 'E': 4, 'J': 4, 'I': 2, 'B': 1, 'K': 8}[k]
	}
	d := b[off:]
	get := func(nm string, i int) float64 {
		p := i*n1 + co[nm]
		if ct[nm] == 'D' {
			return math.Float64frombits(binary.BigEndian.Uint64(d[p:]))
		}
		return float64(math.Float32frombits(binary.BigEndian.Uint32(d[p:])))
	}
	geti := func(nm string, i int) int32 { return int32(binary.BigEndian.Uint32(d[i*n1+co[nm]:])) }
	c0 := geti("CADENCENO", 0)
	n := int(geti("CADENCENO", n2-1)-c0) + 1
	if n > 40000 || n < 100 {
		return nil, fmt.Errorf("cadences %d", n)
	}
	mk := func() []float64 {
		r := make([]float64, n)
		for i := range r {
			r[i] = math.NaN()
		}
		return r
	}
	l := &LC{name: name, sector: atoi(h0["QUARTER"]), crowd: atof(h["CROWDSAP"]), t: mk(), f: mk(), s: mk(), bg: mk(), c1: mk(), c2: mk(), q: make([]int32, n), cad0: c0}
	l.tic, _ = strconv.ParseInt(h0["KEPLERID"], 10, 64)
	var ra []float64
	for i := 0; i < n2; i++ {
		j := int(geti("CADENCENO", i) - c0)
		if j < 0 || j >= n {
			continue
		}
		q := geti("SAP_QUALITY", i)
		l.q[j] = q
		l.t[j] = get("TIME", i)
		l.s[j] = get("SAP_FLUX", i)
		l.bg[j] = get("SAP_BKG", i)
		l.c1[j] = get("MOM_CENTR1", i) - get("POS_CORR1", i)
		l.c2[j] = get("MOM_CENTR2", i) - get("POS_CORR2", i)
		if q&qbad == 0 && !math.IsNaN(l.t[j]) {
			l.f[j] = get("PDCSAP_FLUX", i)
			if !math.IsNaN(l.f[j]) && l.s[j] > 0 {
				ra = append(ra, l.f[j]/l.s[j])
			}
		}
	}
	if len(ra) < 100 {
		return nil, fmt.Errorf("no data")
	}
	return l, nil
}

func median(x []float64) float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	n := len(y)
	if n == 0 {
		return math.NaN()
	}
	if n%2 == 1 {
		return y[n/2]
	}
	return .5 * (y[n/2-1] + y[n/2])
}

// slow trend: running median over 41 readings (20 h); near the ends of a piece the window is shifted, not cut. Pieces are split at gaps over 5 h.
func detrend(f []float64) []float64 {
	n := len(f)
	tr := make([]float64, n)
	for i := range tr {
		tr[i] = math.NaN()
	}
	const H = 20
	a := 0
	var w []float64
	for a < n {
		if math.IsNaN(f[a]) {
			a++
			continue
		}
		last, gap, e := a, 0, a
		for e < n && gap < 11 {
			if math.IsNaN(f[e]) {
				gap++
			} else {
				gap, last = 0, e
			}
			e++
		}
		if last-a >= 60 {
			med := make([]float64, last-a+1)
			for i := a; i <= last; i++ {
				lo, hi := i-H, i+H
				if lo < a {
					lo, hi = a, a+2*H
				}
				if hi > last {
					lo, hi = last-2*H, last
				}
				w = w[:0]
				for k := lo; k <= hi; k++ {
					if f[k] == f[k] {
						v := f[k]
						p := len(w)
						w = append(w, v)
						for p > 0 && w[p-1] > v {
							w[p] = w[p-1]
							p--
						}
						w[p] = v
					}
				}
				if m := len(w); m > 15 {
					med[i-a] = .5 * (w[(m-1)/2] + w[m/2])
				} else {
					med[i-a] = math.NaN()
				}
			}
			// smooth the medians a little
			for i := range med {
				s, c := 0.0, 0.0
				for k := i - 4; k <= i+4; k++ {
					if k >= 0 && k < len(med) && med[k] == med[k] {
						s += med[k]
						c++
					}
				}
				if c > 0 {
					tr[a+i] = s / c
				}
			}
		}
		a = last + 1
	}
	return tr
}

type tmpl struct {
	g    []float64
	off  int // reading of the peak in g
	norm float64
}

var T []tmpl

func initT() {
	for q, w := range widths {
		pre := int(math.Ceil(w/cad)) + 1
		post := int(math.Ceil(6*w/cad)) + 2
		g := shape(w, float64(pre)+phases[q], pre+post)
		T = append(T, tmpl{g, pre, 0})
	}
}

type ev struct {
	pk, wi, sign int
	snr          float64
}

// matched filter: best amplitude over its error, the error taken from the spread of the filter output within a day either side
func filter(r []float64, k int) []float64 {
	n := len(r)
	g, off := T[k].g, T[k].off
	c := make([]float64, n)
	for i := range c {
		c[i] = math.NaN()
	}
	gg := 0.0
	for _, v := range g {
		gg += v * v
	}
	for i := 0; i < n; i++ {
		if math.IsNaN(r[i]) {
			continue
		}
		s, w := 0.0, 0.0
		lo := i - off
		for j, v := range g {
			x := lo + j
			if x >= 0 && x < n && r[x] == r[x] {
				s += v * r[x]
				w += v * v
			}
		}
		if w > .7*gg {
			c[i] = s / math.Sqrt(w)
		}
	}
	// spread in blocks of half a day, each from its three-block neighbourhood
	const L = 96
	nb := n/L + 1
	bl := make([][]float64, nb)
	step := 1

	for i := 0; i < n; i += step {
		if !math.IsNaN(c[i]) {
			bl[i/L] = append(bl[i/L], c[i])
		}
	}
	sd := make([]float64, nb)
	var y []float64
	for b := range sd {
		y = y[:0]
		for j := b - 2; j <= b+2; j++ {
			if j >= 0 && j < nb {
				y = append(y, bl[j]...)
			}
		}
		if len(y) < 80 {
			sd[b] = math.NaN()
			continue
		}
		sort.Float64s(y)
		m := len(y)
		sd[b] = (y[int(.8413*float64(m))] - y[int(.1587*float64(m))]) / 2
	}
	for i := range c {
		c[i] /= sd[i/L]
	}
	return c
}

func search(r []float64, thr float64, both bool) (evs []ev, sds []float64) {
	n := len(r)
	best := make([]float64, n)
	bk := make([]int8, n)
	neg := make([]float64, n)
	nk := make([]int8, n)
	for k := range T {
		c := filter(r, k)
		for i, v := range c {
			if v > best[i] {
				best[i], bk[i] = v, int8(k)
			}
			if -v > neg[i] {
				neg[i], nk[i] = -v, int8(k)
			}
		}
	}
	for s, x := range [][]float64{best, neg} {
		if s == 1 && !both {
			break
		}
		for {
			m, mi := thr, -1
			for i, v := range x {
				if v > m {
					m, mi = v, i
				}
			}
			if mi < 0 {
				break
			}
			k := int(bk[mi])
			sg := 1
			if s == 1 {
				k, sg = int(nk[mi]), -1
			}
			evs = append(evs, ev{mi, k, sg, m})
			w := int(6*widths[k]/cad) + 4
			for i := mi - w; i <= mi+w; i++ {
				if i >= 0 && i < n {
					x[i] = 0
				}
			}
			if len(evs) > 40 {
				break
			}
		}
	}
	return
}

func pct(y []float64, p float64) float64 { return y[int(p*float64(len(y)-1))] }

func main() {
	list := flag.String("list", "", "lines: file[,erg per second of equivalent duration]")
	out := flag.String("out", "o", "prefix")
	nd := flag.Int("n", 64, "downloads at once")
	inj := flag.Int("inj", 0, "planted flares per light curve")
	thr := flag.Float64("thr", 6, "threshold")
	flag.Parse()
	initT()
	fh, _ := os.Open(*list)
	jobs := make(chan [2]string, 2000000)
	sc := bufio.NewScanner(fh)
	nj := 0
	for sc.Scan() {
		p := append(strings.Split(sc.Text(), ","), "1")
		jobs <- [2]string{p[0], p[1]}
		nj++
	}
	close(jobs)
	type raw struct {
		b []byte
		j [2]string
	}
	rc := make(chan raw, 60)
	cl := &http.Client{Transport: &http.Transport{Proxy: http.ProxyFromEnvironment, MaxIdleConnsPerHost: 400, DisableCompression: true, WriteBufferSize: 1 << 14, ReadBufferSize: 1 << 18}, Timeout: 120 * time.Second}
	var fail, bytesN, done, nev int64
	var wg, wc sync.WaitGroup
	ff, _ := os.Create(*out + ".fail")
	var fmu sync.Mutex
	for i := 0; i < *nd; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for j := range jobs {
				ok := false
				for try := 0; try < 6 && !ok; try++ {
					r, e := cl.Get(url(j[0]))
					if e == nil {
						b, e2 := io.ReadAll(r.Body)
						r.Body.Close()
						if e2 == nil && r.StatusCode == 200 {
							rc <- raw{b, j}
							atomic.AddInt64(&bytesN, int64(len(b)))
							ok = true
							break
						}
						if r.StatusCode == 404 {
							break
						}
					}
					time.Sleep(time.Duration(300<<try) * time.Millisecond)
				}
				if !ok {
					atomic.AddInt64(&fail, 1)
					fmu.Lock()
					fmt.Fprintln(ff, j[0])
					fmu.Unlock()
				}
			}
		}()
	}
	go func() { wg.Wait(); close(rc) }()
	fe, _ := os.Create(*out + ".ev")
	fs, _ := os.Create(*out + ".csv")
	fi, _ := os.Create(*out + ".inj")
	fj, _ := os.Create(*out + ".iev")
	bj := bufio.NewWriterSize(fj, 1<<20)
	defer bj.Flush()
	nrec := 0
	be, bs, bi := bufio.NewWriterSize(fe, 1<<20), bufio.NewWriterSize(fs, 1<<20), bufio.NewWriterSize(fi, 1<<20)
	fmt.Fprintln(bs, "tic,sector,days,rvar_pct,sd2_ppm,crowd,npos,nneg")
	var mu sync.Mutex
	t0 := time.Now()
	for w := 0; w < 4; w++ {
		wc.Add(1)
		go func() {
			defer wc.Done()
			for x := range rc {
				l, e := parse(x.b, x.j[0])
				if e != nil {
					atomic.AddInt64(&fail, 1)
					continue
				}
				n := len(l.f)
				var g []float64
				for _, v := range l.f {
					if v == v {
						g = append(g, v)
					}
				}
				med := median(g)
				if !(med > 0) {
					continue
				}
				nf := make([]float64, n)
				for i := range nf {
					nf[i] = l.f[i]/med - 1
				}
				run := func(f []float64, both bool) ([]ev, []float64) {
					tr := detrend(f)
					r := make([]float64, n)
					for i := range r {
						r[i] = f[i] - tr[i]
					}
					e, _ := search(r, *thr, both)
					return e, r
				}
				evs, res := run(nf, true)
				var good []float64
				for _, v := range res {
					if v == v {
						good = append(good, v)
					}
				}
				if len(good) < 500 {
					continue
				}
				// variability range from 1-hour means
				var hm []float64
				for a := 0; a+4 <= n; a += 4 {
					s, c := 0.0, 0
					for i := a; i < a+4; i++ {
						if nf[i] == nf[i] {
							s += nf[i]
							c++
						}
					}
					if c > 2 {
						hm = append(hm, s/float64(c))
					}
				}
				sort.Float64s(hm)
				rv := math.NaN()
				if len(hm) > 40 {
					rv = 100 * (pct(hm, .95) - pct(hm, .05))
				}
				sort.Float64s(good)
				sd := (pct(good, .8413) - pct(good, .1587)) / 2
				type rec struct {
					r []float64
					v ev
				}
				var recs []rec
				var irow []string
				var irec []int
				if *inj > 0 {
					C := atof(x.j[1])
					rg := rand.New(rand.NewSource(l.tic*200 + int64(l.sector)))
					// a few planted flares at a time, well apart
					for d := 0; d < *inj; d += 5 {
						f := append([]float64(nil), nf...)
						type pl struct {
							c         int
							le, w, pf float64
						}
						var ps []pl
						for q := 0; q < 5; q++ {
							p := pl{c: q*n/5 + rg.Intn(n/5-40) + 20, le: 33.5 + 2*rg.Float64(), w: math.Pow(10, .5+1.5*rg.Float64())}
							p.pf = rg.Float64()
							m := int(20*p.w/cad) + 5
							g := shape(p.w, float64(int(p.w/cad)+2)+p.pf, m)
							s := 0.0
							for _, v := range g {
								s += v
							}
							a := math.Pow(10, p.le) / C / (s * cad * 60)
							for i, v := range g {
								if y := p.c + i - int(p.w/cad) - 2; y >= 0 && y < n {
									f[y] += a * v
								}
							}
							ps = append(ps, p)
						}
						e, r := run(f, false)
						for _, p := range ps {
							sn, wi, ed := 0.0, -1, 0.0
							var bv ev
							for _, v := range e {
								if d := v.pk - p.c; float64(d) >= -p.w/cad-2 && float64(d) <= p.w/cad+2 && v.snr > sn {
									sn, wi = v.snr, v.wi
									ed = equiv(r, v)
									bv = v
								}
							}
							on := 0
							if nf[p.c] == nf[p.c] && res[p.c] == res[p.c] {
								on = 1
							}
							irow = append(irow, fmt.Sprintf("%d,%d,%d,%.3f,%.2f,%.2f,%d,%.4g", l.tic, l.sector, on, p.le, p.w, sn, wi, ed))
							if wi >= 0 {
								irec = append(irec, len(recs))
								recs = append(recs, rec{r, bv})
							} else {
								irec = append(irec, -1)
							}
						}
					}
				}
				mu.Lock()
				np, nn := 0, 0
				for _, v := range evs {
					if v.sign > 0 {
						np++
					} else {
						nn++
					}
				}
				fmt.Fprintf(bs, "%d,%d,%.3f,%.4f,%.1f,%.4f,%d,%d\n", l.tic, l.sector, float64(len(good))*cad/1440, rv, sd*1e6, l.crowd, np, nn)
				for i, s := range irow {
					k := -1
					if irec[i] >= 0 {
						k = nrec + irec[i]
					}
					fmt.Fprintf(bi, "%s,%d\n", s, k)
				}
				for _, v := range evs {
					record(be, l, res, v, sd, rv, med)
					nev++
				}
				for _, z := range recs {
					record(bj, l, z.r, z.v, sd, rv, med)
					nrec++
				}
				done++
				if done%20000 == 0 {
					s := time.Since(t0).Seconds()
					fmt.Printf("%d/%d %.0f files/s %.0f MB/s ev %d fail %d\n", done, nj, float64(done)/s, float64(bytesN)/1e6/s, nev, fail)
				}
				mu.Unlock()
			}
		}()
	}
	wc.Wait()
	be.Flush()
	bs.Flush()
	bi.Flush()
	bj.Flush()
	ff.Close()
	s := time.Since(t0).Seconds()
	fmt.Printf("DONE %d/%d %.0f s %.0f files/s %.0f MB/s ev %d fail %d\n", done, nj, s, float64(done)/s, float64(bytesN)/1e6/s, nev, fail)
}

func record(w io.Writer, l *LC, res []float64, v ev, sd, rv, med float64) {
	n := len(res)
	hd := []float64{float64(l.tic), float64(l.sector), float64(v.pk) + float64(l.cad0), l.t[v.pk], float64(v.sign), v.snr, widths[v.wi], equiv(res, v), sd, rv, l.crowd, med}
	binary.Write(w, binary.LittleEndian, hd)
	sn := make([]float32, 0, 6*SN)
	for _, a := range [][]float64{res, l.s, l.bg, l.c1, l.c2} {
		for k := 0; k < SN; k++ {
			y := v.pk - PRE + k
			z := math.NaN()
			if y >= 0 && y < n {
				z = a[y]
			}
			sn = append(sn, float32(z))
		}
	}
	for k := 0; k < SN; k++ {
		y := v.pk - PRE + k
		z := -1.0
		if y >= 0 && y < n {
			z = float64(l.q[y])
		}
		sn = append(sn, float32(z))
	}
	binary.Write(w, binary.LittleEndian, sn)
}

// equivalent duration in seconds: amplitude of the best template times its area
func equiv(r []float64, v ev) float64 {
	g, off := T[v.wi].g, T[v.wi].off
	s, w, a := 0.0, 0.0, 0.0
	for j, x := range g {
		a += x
		y := v.pk - off + j
		if y >= 0 && y < len(r) && r[y] == r[y] {
			s += x * r[y]
			w += x * x
		}
	}
	return s / w * a * cad * 60
}
