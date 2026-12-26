"""Extract the predicted positions, spatial controls, and two fixed fields."""
from frames import measure,Path,pd,np,sys
def extract(cache):
 cache.mkdir(exist_ok=True,parents=True)
 images=pd.read_csv('images.csv',float_precision='round_trip')
 records=[]; values={}; cutouts={}; fixed=[];fields={}
 for r in images.itertuples(index=False):
  row,z,sky=measure(r,cache)
  records.append(row);values[r.key]=z
  if r.date in ('2024-10-03','2024-10-30','2024-11-08'):
   cutouts[r.key]=sky.ravel()
  if r.date in ('2024-10-30','2024-11-08'):
   for date in ('2024-10-30','2024-11-08'):
    loc=images[images.date==date].iloc[0]
    test,_,field=measure(r._replace(ra=loc.ra,dec=loc.dec),cache)
    print(date,r.key,test['x'],test['y'],test['z'],flush=True)
    fields[r.key+'_'+date]=field.ravel()
    fixed.append([r.key,date,loc.ra,loc.dec,test['z']])
 d=images.merge(pd.DataFrame(records),on='key',suffixes=('_wcs','_aligned'))
 d.to_csv('measured.csv',index=False,float_format='%.14g')
 pd.DataFrame(values).to_csv('scores.csv',index=False,float_format='%.6g')
 pd.DataFrame(cutouts).to_csv('cutouts.csv',index=False,float_format='%.3f')
 pd.DataFrame(fields).to_csv('fields.csv',index=False,float_format='%.3f')
 pd.DataFrame(fixed,columns=['key','field','ra','dec','z']).to_csv('fixed.csv',index=False,float_format='%.14g')
if __name__=='__main__':extract(Path(sys.argv[1]))
