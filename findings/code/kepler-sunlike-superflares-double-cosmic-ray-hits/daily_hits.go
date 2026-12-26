// crday: how many cosmic-ray hits did Kepler's own cleaner take out, reading by reading?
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
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const base = "https://stpubdata.s3.us-east-1.amazonaws.com/"
const qmask = 1130799
const NC = 75000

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

type col struct {
	off, n int
	typ    byte
}

// per reading: good files, aperture pixel readings, aperture hits above 5,10,20,40 e-/s, all pixel readings, all hits above the same
type T struct{ v [11]int64 }

var tot [NC]T
var tim [NC]float64
var mu sync.Mutex

func proc(raw []byte) error {
	gz, e := gzip.NewReader(bytes.NewReader(raw))
	if e != nil {
		return e
	}
	var bb bytes.Buffer
	bb.Grow(len(raw) * 4)
	if _, e = io.Copy(&bb, gz); e != nil {
		return e
	}
	b := bb.Bytes()
	_, off := parseHdr(b, 0)
	h1, off := parseHdr(b, off)
	if off < 0 {
		return fmt.Errorf("short")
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
	h2, off3 := parseHdr(b, off+(n1*n2+2879)/2880*2880)
	if off3 < 0 {
		return fmt.Errorf("no aperture")
	}
	np := atoi(h2["NAXIS1"]) * atoi(h2["NAXIS2"])
	m := make([]int32, np)
	for i := range m {
		m[i] = int32(binary.BigEndian.Uint32(b[off3+4*i:]))
	}
	loc := make(map[int32]*T, n2)
	lt := make(map[int32]float64, n2)
	th := [4]float32{5, 10, 20, 40}
	cc, cq, ct, cr, cf := cols["CADENCENO"], cols["QUALITY"], cols["TIME"], cols["COSMIC_RAYS"], cols["FLUX"]
	for i := 0; i < n2; i++ {
		row := d[i*n1 : (i+1)*n1]
		q := int32(binary.BigEndian.Uint32(row[cq.off:]))
		tm := math.Float64frombits(binary.BigEndian.Uint64(row[ct.off:]))
		if q&qmask != 0 || math.IsNaN(tm) {
			continue
		}
		c := int32(binary.BigEndian.Uint32(row[cc.off:]))
		t := &T{}
		t.v[0] = 1
		for p := 0; p < np; p++ {
			fl := math.Float32frombits(binary.BigEndian.Uint32(row[cf.off+4*p:]))
			if fl != fl {
				continue
			}
			v := math.Float32frombits(binary.BigEndian.Uint32(row[cr.off+4*p:]))
			ap := m[p]&2 != 0
			t.v[6]++
			if ap {
				t.v[1]++
			}
			for k := 0; k < 4; k++ {
				if v > th[k] {
					t.v[7+k]++
					if ap {
						t.v[2+k]++
					}
				}
			}
		}
		loc[c] = t
		lt[c] = tm
	}
	mu.Lock()
	for c, t := range loc {
		if c >= 0 && c < NC {
			for k := range t.v {
				tot[c].v[k] += t.v[k]
			}
			tim[c] = lt[c]
		}
	}
	mu.Unlock()
	return nil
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
	var ndone, nfail int64
	sem := make(chan struct{}, *nc)
	var wg sync.WaitGroup
	t0 := time.Now()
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
					sem <- struct{}{}
					err := proc(b)
					<-sem
					if err == nil {
						if n := atomic.AddInt64(&ndone, 1); n%2000 == 0 {
							fmt.Println(n, len(order), int(time.Since(t0).Seconds()), "s")
						}
						continue
					}
				}
				atomic.AddInt64(&nfail, 1)
			}
		}()
	}
	for _, k := range order {
		jobs <- k
	}
	close(jobs)
	wg.Wait()
	f, _ := os.Create(*outp)
	w := bufio.NewWriter(f)
	for c := range tot {
		if tot[c].v[0] > 0 {
			fmt.Fprintf(w, "%d %.5f", c, tim[c])
			for _, v := range tot[c].v {
				fmt.Fprintf(w, " %d", v)
			}
			fmt.Fprintln(w)
		}
	}
	w.Flush()
	f.Close()
	fmt.Println("DONE", ndone, "failed", nfail, int(time.Since(t0).Seconds()), "s")
}
