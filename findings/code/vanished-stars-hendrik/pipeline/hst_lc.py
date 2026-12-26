"""lc.py: light curve of NGC1637_V1 as table (json) and figure"""
import json,pickle,collections; import numpy as np; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from datetime import date
O="RESULTS/hst_sued/"; T=[]
def add(d,flt,inst,f,e,note=""):
    det=f>3*e; T.append(dict(date=d,filter=flt,inst=inst,flux_uJy=round(float(f),2),err_uJy=round(float(e),2),mag_AB=round(23.9-2.5*np.log10(f),2) if det else None,err=round(1.0857*np.hypot(e/f,.05),2) if det else None,lim3sig_AB=None if det else round(23.9-2.5*np.log10(max(f,0)+3*e),2),note=note))
C=json.load(open(O+"result.json")); K=[k for k in C["kandidaten"] if k["id"]=="NGC1637_V1"][0]
for a in json.load(open("vet/N1637all.json"))["lc"]["0"]:
    if "u6fv04" in a["obs"] or "u6fv08" in a["obs"]: continue
    if a["m"]!=a["m"] and "2024" not in a["date"]: continue
    w="wfpc2" in a["obs"]
    if a["m"]==a["m"]: f=10**(-.4*(a["m"]-(.39 if w else 0)-23.9)); 
    s={"1994-09-11":.15,"2024-08-03":.28}.get(a["date"],.05 if "f450w" not in a["obs"] else .23)
    if a["m"]==a["m"]: add(a["date"],a["flt"],"HST "+a["inst"],f,f*s/1.0857 if a["flt"]!="F555W" or "2024" not in a["date"] else f*.35,"Aperturkorrektur -0.39 mag eingerechnet" if w else "")
    else: add(a["date"],a["flt"],"HST "+a["inst"],0,.048,"")
add("1994-09-11","F606W","HST WFPC2/PC",10**(-.4*(23.55-.39-23.9)),10**(-.4*(23.55-.39-23.9))*.15/1.0857,"Aperturkorrektur -0.39 mag eingerechnet")
G=collections.defaultdict(list)
for p in("gr_efosc.pkl","fors.pkl"):
    for r in pickle.load(open(p,"rb")):
        if "err" in r or r["reg"]<0: continue
        G[(r["date"][:10],r["filt"],os_ if (os_:="WFI" if "WFI" in r["fn"] else "NTT/EFOSC" if "EFOSC" in r["fn"] else "VLT/FORS") else 0)].append((r["f"],max(r["e"],r["e84"]*.9)))
for (d,b,i),v in G.items(): f,e=np.array(v).T; w=1/e**2; add(d,b,"ESO "+i,(f*w).sum()/w.sum(),w.sum()**-.5)
for b,r in pickle.load(open("niri.pkl","rb")): add("2004-12-19",b,"Gemini/NIRI",r["f"],r["e"],"Ueberschuss gegen JWST 2024")
for r in pickle.load(open("gr_ps1.pkl","rb")): add("2012-07-01",r["filt"],"Pan-STARRS Stapel 2010-2014",r["f"],r["e"])
for r in [r for r in pickle.load(open("gr_legacy.pkl","rb")) if "err" not in r and "_LS_" in r["fn"]]: add({"z":"2018-06-01","i":"2018-10-05"}.get(r["filt"],"2018-10-05"),r["filt"],"DECam Legacy DR10 (2016-2019)",r["f"],r["e"])
T=[t for t in T if not(t["inst"].startswith("DECam") and t["filter"]=="i")] # no i-band exposure listed for this position
T.sort(key=lambda t:t["date"]); json.dump(T,open("lc1637.json","w"),indent=0)
for t in T: print(t["date"],t["filter"],t["inst"],t["flux_uJy"],t["err_uJy"],t["mag_AB"],t["err"],t["lim3sig_AB"])
grp={"F555W":0,"V":0,"F606W":0,"R":1,"r":1,"I":1,"F814W":1,"z":1,"J":2,"H":2,"K":2}; col=["#257de0","#f47230","#00b894"]; nm=["V (F555W, F606W)","R bis z (F814W)","J"]; yr=lambda d:(lambda x:x.year+(x.timetuple().tm_yday-1)/365.25)(date.fromisoformat(d))
fig,ax=plt.subplots(1,2,figsize=(12,5),sharey=True,gridspec_kw=dict(width_ratios=[1,1.35],wspace=.04),facecolor="#ffffff")
for a in ax:
    a.set_facecolor("#ffffff"); a.grid(axis="y",color="#e4e3df",lw=.8); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in("top","right","left")]; a.tick_params(colors="#52514e",length=0); a.spines["bottom"].set_color("#c3c2b7")
    for t in T:
        g=grp.get(t["filter"]); 
        if g is None or t["filter"] in "HK": continue
        x=yr(t["date"])
        if t["mag_AB"]: a.errorbar(x,t["mag_AB"],t["err"],fmt="o",ms=8,color=col[g],mec="#ffffff",mew=1.5,elinewidth=1.5,zorder=3)
        else: a.annotate("",(x,t["lim3sig_AB"]+.45),(x,t["lim3sig_AB"]),arrowprops=dict(arrowstyle="-|>",color=col[g],lw=1.6)); a.plot([x],[t["lim3sig_AB"]],marker="_",ms=11,mew=2,color=col[g])
ax[0].set_xlim(2001.05,2002.8); ax[1].set_xlim(1993,2026); ax[0].set_ylim(27.4,21.2); ax[0].set_xticks([2001.0833+.0,2001.5,2002,2002.5],["Feb. 2001","Juli 2001","Jan. 2002","Juli 2002"])
ax[0].set_ylabel("Helligkeit (AB-Magnitude, oben heller)",color="#52514e"); ax[0].set_title("2001 bis 2002: hell und leicht veränderlich",loc="left",fontsize=10.5,color="#0b0b0b"); ax[1].set_title("1994 bis 2024: optisch verschwunden zwischen Sept. 2002 und Feb. 2010",loc="left",fontsize=10.5,color="#0b0b0b")
for x,y,s,ha in((2010.4,25.25,"ESO/WFI\n10.2.2010","left"),(2005.6,22.25,"Gemini J\nDez. 2004","left"),(2023.9,24.9,"HST 2024","right"),(1994.0,22.75,"HST 1994","left")): ax[1].text(x,y,s,fontsize=9,color="#52514e",ha=ha)
h=[plt.Line2D([],[],marker="o",ls="",ms=8,color=c,label=n) for c,n in zip(col,nm)]+[plt.Line2D([],[],marker=r"$\downarrow$",ls="",ms=10,color="#52514e",label="Obergrenze (3σ)")]; fig.legend(handles=h,loc="lower center",ncol=4,frameon=False,fontsize=10,bbox_to_anchor=(.5,-.03)); fig.suptitle("NGC1637_V1: Helligkeit des Sterns",x=.125,ha="left",fontsize=13,color="#0b0b0b"); fig.savefig(O+"png/lc_NGC1637_V1.png",dpi=130,bbox_inches="tight",facecolor="#ffffff")
