from nanalysis import *
def build():
 d=pd.read_csv('nirm.csv')
 sky=np.load('nirm.npz')['sky'][:,2]
 # 0.30 arcsec scan grid, including the origin, out to 7 arcsec
 use=(R<=7.0)&(np.indices(R.shape)%2==0).all(axis=0)
 names=[str(s.id)+s.band for s in d.itertuples()]
 for k in [30,45,60,75,90]:
  m=np.array([aperture(x,k/100) for x in sky])
  # Units 10^-5 microJy, fixed source and control tracks
  df=pd.DataFrame(np.rint(m[:,use].T*1e5),columns=names)
  df.insert(0,'north',np.rint(V[use]/.3));df.insert(0,'east',np.rint(U[use]/.3))
  assert np.isfinite(df).all().all()
  df.astype(int).to_csv('ap%02d.csv'%k,index=False)
if __name__=='__main__':build()
