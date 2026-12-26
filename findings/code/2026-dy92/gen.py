from geometry import *
x=pd.read_csv('field.csv')
d=pd.DataFrame(dict(mjd=x.mjd,site=x.station,label=x.tag,ra=x.ra,dec=x.dec,band=x.mag.str[-1]))
for l in json.load(open('apiobs.json'))[0]['OBS80'].splitlines():
 assert len(l)==80 and l[14]=='C'
 t=Time(l[15:25].replace(' ','-')).mjd+float('0'+l[25:32].strip())
 a=15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600)
 b=(int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600)*(-1 if l[44]=='-' else 1)
 d.loc[len(d)]=[t,l[77:80],'DY92',a,b,l[70]]
prepare(d)
