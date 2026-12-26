"""Offline replay from intermediate data, including a fresh local fit."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from binary import *
from photometry import ratios
from passage import crossing
import nodip
from measure import select

assert h.visit.equals(a.visit) and nodip.a.visit.equals(a.visit)
x=pd.read_csv('used.csv')
assert len(x)==45 and len(pd.read_csv('reserve.csv'))==5
cube=np.loadtxt('stamps.csv',delimiter=',').reshape(len(x),23,23)
r=select(np.pad(cube,((0,0),(27,27),(27,27))),x,prt=False)
assert np.max(np.abs(r[['east','north']].values[clear]-obs[clear]))<0.2
for model,table in [(None,'circular'),(nodip,'excluded')]:
    p=pd.read_csv(table+'.csv')
    assert p.score.iloc[6]>30
    for row in p.iloc[:6].values:
        z=(model.fit if model else fit)(row[1:6])
        assert abs(z[0]-row[0])<.001
        assert abs(mass(z[2],z[1])-row[-1])<.001
    print(table, 'periods in days',p.period_day[:6].round(5).values)
q=crossing()
np.testing.assert_allclose(q,pd.read_csv('passage.csv'),atol=.001)
assert (q.at_0341_km<465).sum()==5
print('December 10 withheld, projected km', q.at_0341_km.round(1).values)
b=ratios(pd.read_csv('light.csv'))
for v in [f'v{i}' for i in range(1,6)]:
    np.testing.assert_allclose(b[v],pd.read_csv('apertures.csv')[v],atol=1e-7)
g=b.query('method=="native" and radius==9').iloc[0]
assert sum(g['f'+str(i)]<1 for i in range(1,6))==4
print('Relative light, 9 pixels',g.v2)
for name,z in pd.read_csv('angles.csv').groupby('visit'):
    control=z.loc[z.angle_deg.between(40,320),'counts_per_second']
    assert len(control)==57 and z.iloc[0].counts_per_second>control.max()
s=pd.read_csv('shuffle.csv').min_score
print('Shuffles as good or better',sum(s[1:]<=s[0]),'of',len(s)-1)
