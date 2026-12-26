"""Use catalog detector tags to check an HSC follow-up footprint."""
import pandas as pd, numpy as np,re
from pathlib import Path
from scipy.optimize import least_squares
def angle(a):
 w=[float(v) for v in a.lstrip('+-').split(':')]
 return (-1 if a.startswith('-') else 1)*(w[0]+w[1]/60+w[2]/3600)
def tangent(ra,dec,ra0,dec0):
 c=np.cos;sn=np.sin
 a,b,a0,b0=[np.deg2rad(x) for x in (ra,dec,ra0,dec0)]
 h=sn(b)*sn(b0)+c(b)*c(b0)*c(a-a0)
 return np.rad2deg(np.stack([c(b)*sn(a-a0),c(b0)*sn(b)-sn(b0)*c(b)*c(a-a0)],axis=1)/h[:,None])
det=pd.read_csv('detectors.csv').sort_values('DET-ID').reset_index(drop=True).iloc[:104]
P=det[['CRPIX1','CRPIX2']].values
M=np.linalg.inv(det[['CD1_1','CD1_2','CD2_1','CD2_2']].values.reshape(-1,2,2))
def distort(par,d):
 x,y,a,b,c,r=par
 R=(d*d).sum(axis=1)
 return d*(1+a+b*R+c*R*R)[:,None]+[x,y]+d[:,::-1]*[-r,r]
def match(par,d,ind):
 pix=P[ind]+np.einsum('nij,nj->ni',M[ind],distort(par,d))
 return np.min(np.c_[pix,[2144,4241]-pix],axis=1)
def allframes(par,d):
 pix=P[None,:,:]+np.einsum('kij,nj->nki',M,distort(par,d))
 margin=np.minimum(pix,[2144,4241]-pix).min(axis=-1)
 j=margin.argmax(axis=1);i=np.arange(len(d))
 return j,margin[i,j],pix[i,j]
def estimate():
 h=pd.read_csv('hsc-anchors.csv');n=h.ccd.values
 d=tangent(*[h[k].values for k in ['ra_deg','dec_deg','ra0','dec0']])
 print('anchors',len(n),len(set(h.visit)))
 for k in [0.,.01,-.01,.04,-.04]:
  a=match([0,0,k,0,0,0],d,n)
  print(k,np.mean(a>0),np.quantile(a,[0,.1,.5,.9,1]))
 train=h.visit.values%4==0
 p=least_squares(lambda p:np.minimum(match(p,d[train],n[train])-85,0),np.zeros(6),loss='soft_l1',f_scale=10).x
 print(p)
 for j in [train,~train]:
  e=match(p,d[j],n[j]);ccd,u,v=allframes(p,d[j]);print(j.sum(),np.mean(e>0),np.mean(n[j]==ccd),np.mean((n[j]==ccd)[u>120]))
 return p
if __name__=='__main__':
 estimate()
