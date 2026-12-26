import re,os
from scipy.stats import chi2
for L in open('arch/list3.txt'):
    l=L.split()[0]; f=f'arch/{l}.out'; t=open(f).read() if os.path.exists(f) else ''
    a=re.search(r'straight .*?extrapolation ([\d.]+)',t); b=re.search(r'PREDICTION.*?chi2 ([\d.]+) for (\d+)',t); y=re.findall(r'^(PS1|ZTF)',t,re.M); c=re.search(r'^CTL (.*)$',t,re.M); al=re.search(r'archive-only straight line: chi2 ([\d.]+)',t); m=re.search(r'JOINT.*?M2 \[(.*?)\]',t); fl=re.findall(r'sigma ([\d. ]+)\|',t)
    if not b: print(l,'years',len(y),'NO RESULT',t.strip()[-150:].replace('\n',' ')); continue
    s,o,n=float(a[1]),float(b[1]),int(b[2]); C=[float(x) for x in c[1].split()] if c else []; p=chi2.sf(o,n); w=sum(x>=o/n for x in C)
    v='SUPPORT' if p>.01 and s-o>25 else ('AGAINST' if p<.001 and w==0 else 'inconclusive')
    print(l,f'yrs {y.count("PS1")}+{y.count("ZTF")} straight {s} orbit {o} /{n} p={p:.2g} own-line {al[1]} | controls n={len(C)} median {sorted(C)[len(C)//2] if C else 0:.2f} worse {w} | {v} | floors {[x.split()[2] for x in fl]} M2 [{m[1] if m else ""}]')
