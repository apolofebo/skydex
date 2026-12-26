"""outer chain stage 1 with fake moons added to the raw group differences"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); import outer1,inj
if __name__=='__main__':
    C=json.load(open(inj.W+'ocat_%s.json'%sys.argv[1])); os.makedirs(outer1.H+'o3',exist_ok=True); outer1.INJ=lambda D,j,y0: inj.add(D,j,C,c0=0,y0=y0)
    for j in sys.argv[2:]: outer1.run('sw',int(j))
