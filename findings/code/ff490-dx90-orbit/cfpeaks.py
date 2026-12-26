"""Post hoc check. Brightest filtered pixel within a FIXED circle. Same region in all four r images."""
from cftest import *
def run():
 q=pd.read_csv('cfmotion.csv');g=np.array([q.RA_pred.mean(),q.DE_pred.mean()])
 fac=np.array([np.cos(np.radians(g[1])),1])*3600
 rng=np.random.default_rng(11574);a=rng.uniform(0,np.pi*2,1023);rho=np.sqrt(rng.uniform(6**2,30**2,1023))
 shifts=np.vstack(([0.,0.],np.c_[rho*np.cos(a),rho*np.sin(a)]))
 q=q[q.band.str.startswith('R')].reset_index(drop=True)
 Y,X=np.mgrid[-12:13,-12:13];D=[];S=[]
 for r in q.itertuples():
  with fits.open('additional/2015FF490_'+r.image[:-3]) as h:
   w=WCS(h[int(r.HDU)].header);im=h[int(r.HDU)].data.astype(float)
   xy=w.all_world2pix(g+shifts/fac,0)+[r.dx,r.dy]
   sigma=r.width
   clean=np.isfinite(im)&(im>0)&(im<60000)
   im[~clean]=np.nanmedian(im[clean])
   fl=gaussian_filter(im,sigma)-gaussian_filter(im,5*sigma)
   fl=(fl-np.nanmedian(fl))/(1.4826*np.nanmedian(abs(fl-np.nanmedian(fl))))
   fl[gaussian_filter(clean.astype(float),sigma)<.98]=np.nan
   xy0=np.rint(xy).astype(int)
   ix=xy0[:,0,None]+X.ravel();iy=xy0[:,1,None]+Y.ravel()
   valid=(ix>12)&(iy>12)&(ix<im.shape[1]-13)&(iy<im.shape[0]-13)
   pix=np.stack([ix,iy],axis=-1)
   du=(pix-xy[:,None])@((w.pixel_scale_matrix.T)*fac)
   region=np.linalg.norm(du,axis=-1)<=2.05
   vals=fl[np.clip(iy,0,im.shape[0]-1),np.clip(ix,0,im.shape[1]-1)]
   complete=(~region|(valid&np.isfinite(vals))).all(axis=1)
   score=np.where(region&np.isfinite(vals),vals,-np.inf)
   sel=score.argmax(axis=1)
   peaks=du[np.arange(len(sel)),sel]
   peaks[~complete]=np.nan
   D.append(peaks);S.append(score.max(axis=1))
 P=q[['Ep','Np']].values
 obs=np.stack(D)
 rms=np.sqrt(np.mean((obs-P[:,None])**2,axis=(0,2)))
 fixed=np.sqrt(np.mean((obs-obs.mean(0)[None])**2,axis=(0,2)))
 strength=np.min(S,axis=0)
 eligible=np.isfinite(rms);eligible[0]=False
 print('r band raw peaks',obs[:,0].round(3),'prediction',P.round(3))
 print('rms prediction',rms[0],'constant',fixed[0],'min score',strength[0],'valid',eligible.sum(),'rms <=',sum(eligible&(rms<=rms[0])),'min score>=',sum(eligible&(strength>=strength[0])),'joint',sum(eligible&(rms<=rms[0])&(strength>=strength[0])))
 pd.DataFrame(dict(east=shifts[:,0],north=shifts[:,1],rms=rms,fixed=fixed,minimum=strength)).to_csv('cfpeaks.csv',index=False)
 np.savez_compressed('cfpeaks.npz',peaks=obs,scores=S)
if __name__=='__main__':run()
