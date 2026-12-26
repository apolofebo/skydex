from fetch import *
import re
def jobs(days='123',dets=range(1,19)):
 return [r for i in dets for y in days for r in rows if 'wfi%02d_'%i in r['key'] and r['key'].split('/')[-1][7]==y]
if __name__=='__main__':
 j=jobs()
 print(len(j),flush=True)
 run(j,n=6)
