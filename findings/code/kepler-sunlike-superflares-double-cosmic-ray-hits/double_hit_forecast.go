// crlag: placebo test. How many two-reading "flares" should chance pairs of cosmic-ray hits make?
// For random Kepler pixel files it takes the hits that Kepler's own cleaner removed (COSMIC_RAYS column), pairs each hit with
// the hits in the same pixel L cadences later (L far from 1, so no flare can link them), and asks whether such a pair,
// had it fallen in back-to-back cadences, would have passed the published light-curve search.
package main

import (
	"bufio"
	"bytes"
	"compress/gzip"
	"encoding/binary"
	"flag"
	"fmt"
	"io"
	"math"
	"net/http"
	"os"
	"sort"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const base = "https://stpubdata.s3.us-east-1.amazonaws.com/"
const M = 15
const qmask = 1130799
const PRE = 34
const NS = 76
const LAG0 = 10
const LAG1 = 49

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
				vt := strings.TrimSpace(c[10:])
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

type col struct {
	off, n int
	typ    byte
}


// Rec header, followed by mask[npix] int32, flux[NS*npix] f32, err[NS*npix] f32, cr[NS*npix] f32
type Rec struct {
	Id, Kic          int32
	Quarter, Channel int32
	Nx, Ny           int32
	Col0, Row0       int32
	Cad0             int32
	Ra, Dec          float64 // RA_OBJ DEC_OBJ
	Crpix1, Crpix2   float64
	Crval1, Crval2   float64
	Cdelt1, Cdelt2   float64
	Pc11, Pc12       float64
	Pc21, Pc22       float64
	Kepmag           float64
	Time             [NS]float64
	Q                [NS]int32
	P1, P2           [NS]float32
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


type Sum struct {
	Kic                     int32
	Quarter, Channel        int32
	Nap, Np, Nuse           int32
	Med, Crowd, Flfrc, Sig  float32
	Nhit, Nhitc             int32 // cleaned pixel hits in the aperture; cadences with any
	N1, NL                  int32 // raw pixel pairs above 8 sigma at lag 1, and summed over lags LAG0..LAG1
	Nplac, Nreal, Nleft     int32
	H5, H10, H20, H40, Npc  int32 // cleaned hits above 5, 10, 20, 40 e-/s in all stamp pixels, and pixel readings
}
type Plac struct { // placebo pair, followed by a Rec cutout and 3 patterns [Np]
	Lag, Npts int32
	Rel, Sig, Med, Crowd, R0, R1 float32
}
type Pair struct { // actual back-to-back raw pair in one pixel
	Kic, Quarter, Cad, Pix int32
	Raw1, Raw2, Cl1, Cl2, Sp, Med, Crowd, Sig float32
	T float64
}

func proc(raw []byte) (s Sum, plac [][]byte, pairs []Pair, err error) {
	gz, e := gzip.NewReader(bytes.NewReader(raw))
	if e != nil {
		err = e
		return
	}
	var bb bytes.Buffer
	bb.Grow(len(raw) * 4)
	if _, err = io.Copy(&bb, gz); err != nil {
		return
	}
	b := bb.Bytes()
	h0, off := parseHdr(b, 0)
	h1, off := parseHdr(b, off)
	if off < 0 {
		err = fmt.Errorf("short")
		return
	}
	n1, n2, nf := atoi(h1["NAXIS1"]), atoi(h1["NAXIS2"]), atoi(h1["TFIELDS"])
	cols := map[string]col{}
	o := 0
	for i := 1; i <= nf; i++ {
		f := h1[fmt.Sprintf("TFORM%d", i)]
		t := f[len(f)-1]
		n := 1
		if len(f) > 1 {
			n = atoi(f[:len(f)-1])
		}
		sz := map[byte]int{'D': 8, 'E': 4, 'J': 4, 'K': 8, 'I': 2, 'B': 1, 'L': 1}[t]
		cols[h1[fmt.Sprintf("TTYPE%d", i)]] = col{o, n, t}
		o += sz * n
	}
	d := b[off : off+n1*n2]
	off2 := off + (n1*n2+2879)/2880*2880
	h2, off3 := parseHdr(b, off2)
	if off3 < 0 {
		err = fmt.Errorf("no aperture")
		return
	}
	nx, ny := atoi(h2["NAXIS1"]), atoi(h2["NAXIS2"])
	np := nx * ny
	mask := make([]int32, np)
	var ap []int
	for i := range mask {
		mask[i] = int32(binary.BigEndian.Uint32(b[off3+4*i:]))
		if mask[i]&2 != 0 {
			ap = append(ap, i)
		}
	}
	rd := func(nm string) []float32 {
		c := cols[nm]
		r := make([]float32, n2*np)
		for i := 0; i < n2; i++ {
			for p := 0; p < np; p++ {
				r[i*np+p] = math.Float32frombits(binary.BigEndian.Uint32(d[i*n1+c.off+4*p:]))
			}
		}
		return r
	}
	fl, er, cr := rd("FLUX"), rd("FLUX_ERR"), rd("COSMIC_RAYS")
	cad := make([]int32, n2)
	q := make([]int32, n2)
	tm := make([]float64, n2)
	p1 := make([]float32, n2)
	p2 := make([]float32, n2)
	for i := 0; i < n2; i++ {
		row := d[i*n1 : (i+1)*n1]
		cad[i] = int32(binary.BigEndian.Uint32(row[cols["CADENCENO"].off:]))
		q[i] = int32(binary.BigEndian.Uint32(row[cols["QUALITY"].off:]))
		tm[i] = math.Float64frombits(binary.BigEndian.Uint64(row[cols["TIME"].off:]))
		p1[i] = math.Float32frombits(binary.BigEndian.Uint32(row[cols["POS_CORR1"].off:]))
		p2[i] = math.Float32frombits(binary.BigEndian.Uint32(row[cols["POS_CORR2"].off:]))
	}
	crowd, flf := atof(h1["CROWDSAP"]), atof(h1["FLFRCSAP"])
	s = Sum{Kic: int32(atoi(h0["KEPLERID"])), Quarter: int32(atoi(h0["QUARTER"])), Channel: int32(atoi(h0["CHANNEL"])), Nap: int32(len(ap)), Np: int32(np), Crowd: float32(crowd), Flfrc: float32(flf)}
	var idx []int
	var f []float64
	var c2 []int32
	var t2 []float64
	for i := 0; i < n2; i++ {
		v := 0.0
		for _, p := range ap {
			v += float64(fl[i*np+p])
		}
		if q[i]&qmask == 0 && !math.IsNaN(v) && !math.IsNaN(tm[i]) {
			idx = append(idx, i)
			f = append(f, v)
			c2 = append(c2, cad[i])
			t2 = append(t2, tm[i])
		}
	}
	if len(idx) < 200 || !(crowd > 0) {
		return
	}
	med := median(f)
	s.Med = float32(med)
	if !(med > 0) {
		return
	}
	for j := range f {
		f[j] = 1 + (f[j]/med-1)/crowd
	}
	var segs []seg
	a := 0
	for j := 1; j <= len(f); j++ {
		if j == len(f) || c2[j]-c2[j-1] > 4 {
			if j-a > 2*M+10 {
				segs = append(segs, seg{a, j})
			}
			a = j
		}
	}
	res, sig, use, evs := search(t2, c2, f, segs, false)
	s.Sig = float32(sig)
	if !(sig > 0) {
		return
	}
	jof := make([]int, n2)
	for i := range jof {
		jof[i] = -1
	}
	for j, i := range idx {
		jof[i] = j
	}
	okev := func(j int) bool { // a two-reading event could start here
		return j >= 3 && j+4 < len(f) && use[j] && use[j+1] && c2[j]-c2[j-3] == 3 && c2[j+4]-c2[j] == 4
	}
	inev := make([]bool, n2) // readings that belong to an actual event in the cleaned light curve
	for _, e := range evs {
		for k := -2; k < e.n+12; k++ {
			if j := e.i0 + k; j >= 0 && j < len(idx) {
				inev[idx[j]] = true
			}
		}
	}
	for j, i := range idx {
		if !use[j] {
			continue
		}
		for p := 0; p < np; p++ {
			s.Npc++
			if c := cr[i*np+p]; c > 5 {
				s.H5++
				if c > 10 {
					s.H10++
				}
				if c > 20 {
					s.H20++
				}
				if c > 40 {
					s.H40++
				}
			}
		}
	}
	hit := make([]bool, n2) // raw (uncleaned) light curve above 5 sigma, single readings
	for j, i := range idx {
		if !use[j] {
			continue
		}
		s.Nuse++
		cs := 0.0
		for _, p := range ap {
			if cr[i*np+p] > 0 {
				s.Nhit++
				cs += float64(cr[i*np+p])
			}
		}
		if res[j]+cs/(med*crowd) > 3*sig && !inev[i] { // loose here; the 5 sigma cut comes once, on the paired readings
			hit[i] = true
		}
		if res[j]+cs/(med*crowd) > 5*sig && !inev[i] {
			s.Nhitc++
		}
		if res[j] > 5*sig && !inev[i] {
			s.Nleft++
		}
	}
	// pixel noise and local baseline
	sp := make([]float64, np)
	for p := 0; p < np; p++ {
		var df []float64
		for i := 1; i < n2; i += 3 {
			if x := float64(fl[i*np+p] - fl[(i-1)*np+p]); !math.IsNaN(x) {
				df = append(df, math.Abs(x))
			}
		}
		sp[p] = median(df) * 1.4826 / math.Sqrt2
	}
	basep := func(i, p int) float64 {
		var y []float64
		for _, k := range []int{-5, -4, -3, -2, 2, 3, 4, 5} {
			if i+k >= 0 && i+k < n2 {
				if v := float64(fl[(i+k)*np+p]); !math.IsNaN(v) {
					y = append(y, v)
				}
			}
		}
		return median(y)
	}
	type pt struct{ h, c []float32 }
	pc := map[int]pt{}
	getp := func(i int) pt { // raw hit pattern and what the cleaner left, pixels above 4 sigma only
		if v, ok := pc[i]; ok {
			return v
		}
		v := pt{make([]float32, np), make([]float32, np)}
		for p := 0; p < np; p++ {
			c := 0.0
			if x := float64(cr[i*np+p]); x > 0 {
				c = x
			}
			if !(sp[p] > 0) {
				continue
			}
			d := float64(fl[i*np+p]) - basep(i, p)
			if math.IsNaN(d) {
				continue
			}
			if d+c > 4*sp[p] {
				v.h[p] = float32(d + c)
			}
			if d > 4*sp[p] {
				v.c[p] = float32(d)
			}
		}
		pc[i] = v
		return v
	}
	emit := func(i, L, npts int, rel, r0, r1 float64, pat []float32) {
		var w bytes.Buffer
		binary.Write(&w, binary.LittleEndian, Plac{int32(L), int32(npts), float32(rel), float32(sig), float32(med), float32(crowd), float32(r0), float32(r1)})
		rec := Rec{Id: 0, Kic: s.Kic, Quarter: s.Quarter, Channel: s.Channel,
			Nx: int32(nx), Ny: int32(ny), Col0: int32(atoi(h2["CRVAL1P"])), Row0: int32(atoi(h2["CRVAL2P"])), Cad0: cad[i],
			Ra: atof(h0["RA_OBJ"]), Dec: atof(h0["DEC_OBJ"]), Crpix1: atof(h2["CRPIX1"]), Crpix2: atof(h2["CRPIX2"]),
			Crval1: atof(h2["CRVAL1"]), Crval2: atof(h2["CRVAL2"]), Cdelt1: atof(h2["CDELT1"]), Cdelt2: atof(h2["CDELT2"]),
			Pc11: atof(h2["PC1_1"]), Pc12: atof(h2["PC1_2"]), Pc21: atof(h2["PC2_1"]), Pc22: atof(h2["PC2_2"]), Kepmag: atof(h0["KEPMAG"])}
		nan := float32(math.NaN())
		out := make([]float32, 3*NS*np)
		for k := range out {
			out[k] = nan
		}
		for k := 0; k < NS; k++ {
			rec.Q[k] = -1
			rec.Time[k] = math.NaN()
			r := i - PRE + k
			if r < 0 || r >= n2 {
				continue
			}
			rec.Q[k], rec.Time[k], rec.P1[k], rec.P2[k] = q[r], tm[r], p1[r], p2[r]
			copy(out[k*np:(k+1)*np], fl[r*np:(r+1)*np])
			copy(out[(NS+k)*np:(NS+k+1)*np], er[r*np:(r+1)*np])
			copy(out[(2*NS+k)*np:(2*NS+k+1)*np], cr[r*np:(r+1)*np])
		}
		binary.Write(&w, binary.LittleEndian, rec)
		binary.Write(&w, binary.LittleEndian, mask)
		binary.Write(&w, binary.LittleEndian, out)
		binary.Write(&w, binary.LittleEndian, pat)
		plac = append(plac, w.Bytes())
	}
	// actual events (lag 1), for the same treatment
	for _, e := range evs {
		s.Nreal++
		emit(idx[e.pair], 1, e.n, 0, res[e.pair], res[e.pair+1], make([]float32, 3*np))
	}
	for j, i := range idx {
		if !hit[i] || !okev(j) || inev[i+1] {
			continue
		}
		for L := LAG0; L <= LAG1; L++ {
			i2 := i + L
			if i2 >= n2 || !hit[i2] || cad[i2]-cad[i] != int32(L) {
				continue
			}
			A, B := getp(i), getp(i2)
			// what the cleaner would leave if the two hits were back to back: the part that lasts two readings,
			// or what it left anyway
			ex, add := 0.0, 0.0
			pat := make([]float32, 3*np) // [0] extra light in reading 1 (cleaned), [1] light in reading 2 (cleaned), [2] light in reading 2 (raw)
			for p := 0; p < np; p++ {
				mn := math.Min(float64(A.h[p]), float64(B.h[p]))
				pat[p] = float32(math.Max(0, mn-float64(A.c[p])))
				pat[np+p] = float32(math.Max(mn, float64(B.c[p])))
				pat[2*np+p] = B.h[p]
			}
			for _, p := range ap {
				ex += float64(pat[p])
				add += float64(pat[np+p])
			}
			r0, r1 := res[j]+ex/(med*crowd), res[j+1]+add/(med*crowd)
			if !(r0 > 5*sig && r1 > 5*sig) {
				continue
			}
			s.Nplac++
			emit(i, L, 2, add/(med*crowd), r0, r1, pat)
		}
	}
	// raw hits above 8 sigma in single aperture pixels: pairs at lag 1 against pairs at long lags
	for _, p := range ap {
		var df []float64
		for i := 1; i < n2; i++ {
			if x := float64(fl[i*np+p] - fl[(i-1)*np+p]); !math.IsNaN(x) {
				df = append(df, math.Abs(x))
			}
		}
		sp := median(df) * 1.4826 / math.Sqrt2
		if !(sp > 0) {
			continue
		}
		rh := make([]float64, n2)
		for j, i := range idx {
			if !okev(j) {
				continue
			}
			var y []float64
			for _, k := range []int{-5, -4, -3, -2, 3, 4, 5, 6} {
				if i+k >= 0 && i+k < n2 {
					if v := float64(fl[(i+k)*np+p]); !math.IsNaN(v) {
						y = append(y, v)
					}
				}
			}
			rw := float64(fl[i*np+p])
			if c := float64(cr[i*np+p]); c > 0 {
				rw += c
			}
			v := rw - median(y)
			if v > 8*sp {
				rh[i] = v
			}
		}
		for i := range rh {
			if rh[i] == 0 {
				continue
			}
			for L := LAG0; L <= LAG1; L++ {
				if i+L < n2 && rh[i+L] > 0 {
					s.NL++
				}
			}
			if i+1 < n2 && rh[i+1] > 0 {
				s.N1++
				g := func(i int) float32 {
					if c := cr[i*np+p]; c > 0 {
						return float32(rh[i]) - c
					}
					return float32(rh[i])
				}
				pairs = append(pairs, Pair{s.Kic, s.Quarter, cad[i], int32(p), float32(rh[i]), float32(rh[i+1]), g(i), g(i + 1), float32(sp), float32(med), float32(crowd), float32(sig), tm[i]})
			}
		}
	}
	return
}

func main() {
	list := flag.String("list", "", "")
	outp := flag.String("out", "out", "")
	nw := flag.Int("n", 64, "")
	nc := flag.Int("c", 4, "decompression slots")
	flag.Parse()
	fh, err := os.Open(*list)
	if err != nil {
		panic(err)
	}
	var order []string
	sc := bufio.NewScanner(fh)
	for sc.Scan() {
		if s := strings.TrimSpace(sc.Text()); s != "" {
			order = append(order, s)
		}
	}
	tr := &http.Transport{Proxy: http.ProxyFromEnvironment, MaxIdleConns: 1000, MaxIdleConnsPerHost: 1000, IdleConnTimeout: 90 * time.Second, DisableCompression: true}
	cl := &http.Client{Transport: tr, Timeout: 120 * time.Second}
	jobs := make(chan string, 1000)
	type R struct {
		s Sum
		p [][]byte
		q []Pair
	}
	resc := make(chan R, 256)
	var nb, ndone, nfail int64
	sem := make(chan struct{}, *nc)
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
				if ok {
					atomic.AddInt64(&nb, int64(len(b)))
					sem <- struct{}{}
					s, p, q, err := proc(b)
					<-sem
					if err == nil {
						resc <- R{s, p, q}
						atomic.AddInt64(&ndone, 1)
						continue
					}
				}
				atomic.AddInt64(&nfail, 1)
				fmt.Fprintln(os.Stderr, "FAIL", k)
			}
		}()
	}
	go func() {
		for _, k := range order {
			jobs <- k
		}
		close(jobs)
		wg.Wait()
		close(resc)
	}()
	fo, _ := os.Create(*outp + ".plac")
	fs, _ := os.Create(*outp + ".sum")
	fp, _ := os.Create(*outp + ".pair")
	bw, bs, bp := bufio.NewWriterSize(fo, 4<<20), bufio.NewWriterSize(fs, 1<<20), bufio.NewWriterSize(fp, 1<<20)
	t0 := time.Now()
	last := t0
	np := 0
	for r := range resc {
		for _, x := range r.p {
			bw.Write(x)
			np++
		}
		binary.Write(bs, binary.LittleEndian, r.s)
		binary.Write(bp, binary.LittleEndian, r.q)
		if time.Since(last) > 15*time.Second {
			last = time.Now()
			el := time.Since(t0).Seconds()
			fmt.Printf("%d/%d files %.0f MB/s %.0f files/s placebo %d fail %d\n", ndone, len(order), float64(nb)/1e6/el, float64(ndone)/el, np, nfail)
		}
	}
	bw.Flush()
	bs.Flush()
	bp.Flush()
	fo.Close()
	fs.Close()
	fp.Close()
	fmt.Printf("DONE %d files %.0f MB %.0f s placebo %d fail %d\n", ndone, float64(nb)/1e6, time.Since(t0).Seconds(), np, nfail)
}
