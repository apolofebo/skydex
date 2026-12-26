// Build: copy flare_search.go next to this file, rename its main() to scanMain(), then "go build".
// Input: one line per light curve with the MAST path and the energy in erg of one second of equivalent duration on that star
// (1.35 x pi R^2 x sigma x 9000^4 x star over 9000 K black body in the Kepler band; 1.35 matches the published energies).
// Output: star, quarter, half-peak width in minutes (0 = mean profile of the paper), planted and measured log10 energy (0 = not found).
// Plant flares of known energy and shape in real Kepler light curves and run the published search on them.
package main

import (
	"bufio"
	"fmt"
	"io"
	"math"
	"math/rand"
	"net/http"
	"os"
	"sync"
	"time"
)

const cadMin = 29.424

// Davenport et al. 2014 template, time in units of the half-peak width
func dav(x float64) float64 {
	if x < -1 {
		return 0
	}
	if x <= 0 {
		return 1 + 1.941*x - .175*x*x - 2.246*x*x*x - 1.125*x*x*x*x
	}
	return .689*math.Exp(-1.6*x) + .303*math.Exp(-.2783*x)
}

var shapes = []float64{0, 6, 10, 17, 30} // 0 = the paper's own mean profile; others: half-peak width in minutes

const NP = 16

// average per reading for a flare that peaks at a random moment inside reading 2; sums to 1
func profile(s int, r *rand.Rand) (p [NP]float64) {
	if shapes[s] == 0 {
		copy(p[2:], []float64{1, .967, .017, .014})
	} else {
		t0 := r.Float64()*cadMin + 2*cadMin
		for i := 0; i < NP*60; i++ {
			t := (float64(i) + .5) / 60 * cadMin
			p[i/60] += dav((t - t0) / shapes[s])
		}
	}
	z := 0.0
	for _, v := range p {
		z += v
	}
	for i := range p {
		p[i] /= z
	}
	return
}

func main() {
	fh, _ := os.Open(os.Args[1])
	type job struct {
		k string
		c float64
	}
	jobs := make(chan job, 5000)
	sc := bufio.NewScanner(fh)
	for sc.Scan() {
		var j job
		fmt.Sscan(sc.Text(), &j.k, &j.c)
		jobs <- j
	}
	close(jobs)
	type lcj struct {
		lc *LC
		c  float64
		n  int64
	}
	lcs := make(chan lcj, 200)
	cl := &http.Client{Transport: &http.Transport{Proxy: http.ProxyFromEnvironment, MaxIdleConnsPerHost: 100}, Timeout: 60 * time.Second}
	var wg, wg2 sync.WaitGroup
	for w := 0; w < 24; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for j := range jobs {
				for try := 0; try < 4; try++ {
					r, err := cl.Get(base + j.k)
					if err != nil {
						continue
					}
					b, err := io.ReadAll(r.Body)
					r.Body.Close()
					if err != nil || r.StatusCode != 200 {
						continue
					}
					if lc, e := parseLC(b); e == nil {
						lcs <- lcj{lc, j.c, int64(lc.kic)*100 + int64(lc.quarter)}
					}
					break
				}
			}
		}()
	}
	go func() { wg.Wait(); close(lcs) }()
	out, _ := os.Create(os.Args[2])
	bw := bufio.NewWriter(out)
	var mu sync.Mutex
	nl := 0
	for w := 0; w < 4; w++ {
		wg2.Add(1)
		go func() {
			defer wg2.Done()
			for j := range lcs {
				lc := j.lc
				rg := rand.New(rand.NewSource(j.n))
				var t, f0 []float64
				var cad []int32
				var raw []float64
				for i := range lc.t {
					if lc.q[i]&qmask == 0 && !math.IsNaN(float64(lc.pdc[i])) && !math.IsNaN(lc.t[i]) {
						t = append(t, lc.t[i])
						cad = append(cad, lc.cad[i])
						raw = append(raw, float64(lc.pdc[i]))
					}
				}
				if len(t) < 500 {
					continue
				}
				med := median(raw)
				for _, v := range raw {
					f0 = append(f0, v/med)
				}
				var segs []seg
				a := 0
				for i := 1; i <= len(t); i++ {
					if i == len(t) || cad[i]-cad[i-1] > 4 {
						if i-a > 2*M+10 {
							segs = append(segs, seg{a, i})
						}
						a = i
					}
				}
				rows := []byte{}
				for s := range shapes {
					for le := 33.6; le < 35.61; le += .1 {
						f := append([]float64(nil), f0...)
						amp := math.Pow(10, le) / j.c / (.0204335 * 86400)
						type pl struct{ c int32 }
						var ps []int32
						st := len(f) / 9
						for q := 0; q < 8; q++ {
							c := cad[0] + int32(q*st+20+rg.Intn(st-40))
							p := profile(s, rg)
							for i := range cad {
								if d := cad[i] - c; d >= 0 && d < NP {
									f[i] += amp * p[d]
								}
							}
							ps = append(ps, c)
						}
						_, _, _, ev := search(t, cad, f, segs, false)
						for _, c := range ps {
							got := 0.0
							for _, e := range ev {
								if d := cad[e.i0] - c; d >= -1 && d <= 6 {
									got = e.ed * j.c
								}
							}
							lg := 0.0
							if got > 0 {
								lg = math.Log10(got)
							}
							rows = append(rows, fmt.Sprintf("%d,%d,%g,%.1f,%.3f\n", lc.kic, lc.quarter, shapes[s], le, lg)...)
						}
					}
				}
				mu.Lock()
				bw.Write(rows)
				nl++
				mu.Unlock()
			}
		}()
	}
	wg2.Wait()
	bw.Flush()
	out.Close()
	fmt.Println("light curves", nl)
}
