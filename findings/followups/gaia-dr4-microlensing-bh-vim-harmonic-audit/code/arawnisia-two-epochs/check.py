"""Offline verification. Refit archived target pixels and summarize the control reductions."""
from compact import contrast_rows
from analyze import D,np,pd,fitrow,scaled,fitdata,drawfits,clean_control_table
def read(name):
    return pd.read_csv(D/(name+'.csv'))
def match(table,expected):
    assert table.key.tolist()==expected.key.tolist()
    cols=expected.select_dtypes(include='number').columns
    np.testing.assert_allclose(table[cols],expected[cols],rtol=2.e-4,atol=1.e-5)
frames=read('frames')
results=pd.DataFrame([fitrow(f) for f in frames.itertuples()])
match(results,read('results'))
sweep=pd.DataFrame([row for f in frames.itertuples() for row in scaled(f)])
match(sweep,read('source_fraction'))
both=read('joint')
compare=read('compact')
rows=[row for f in frames.itertuples() if f.key in ['Bi','Br'] for row in contrast_rows(f,both)]
match(pd.DataFrame(rows,columns=compare.columns),compare)
stars=read('stars')
inj=read('injections')
roles=read('roles')
assert not roles.duplicated(['key','star']).any()
assert set(map(tuple,inj[['key','star']].values))==set(map(tuple,roles[roles.role=='holdout'][['key','star']].values))
assert len(inj)==366
assert stars.loc[0,'source_id']==1863548552693642496
summary=clean_control_table(inj).merge(results[['key','sep','fraction','radius255','fwhm_proxy']])
print('Fitted pair fractions from the archive pixels and empirical checks')
print(summary.round(5).to_string(index=False))
sharp=summary[summary.fwhm_proxy<2]
assert len(sharp)==7 and sharp.n.sum()==206
assert ((sharp.fraction>sharp.low)&(sharp.fraction<sharp.high)&(sharp.fraction<sharp.small11)).all()
assert sharp.small11.min()>.074 and sharp.fraction.max()<.0057
assert abs(sharp.radius255).max()<.024
colors=read('colors')
assert len(colors)==160 and colors.star.nunique()==75
factor=.11*10**(.4*(stars.loc[colors.star,'phot_g_mean_mag'].to_numpy()-stars.loc[0,'phot_g_mean_mag']))
np.testing.assert_allclose(factor,colors.factor)
assert colors.recovered.min()>.054 and colors.recovered75.min()>.042
print('Field-star stress test, 75 distinct stars')
print(colors.groupby('key')[['recovered','recovered75']].agg(['min','median','max']).round(5))
grid=read('grid')
assert set(grid.key)==set(sharp.key) and len(grid)==7*481
assert grid.groupby('key').draw.nunique().eq(481).all()
assert grid.fraction.max()<.0201
for f in frames.itertuples():
    if f.key in sharp.key.values:
        test=next(drawfits(f))
        np.testing.assert_allclose(test['fraction'],grid[(grid.key==f.key)&(grid.draw==0)].fraction.iloc[0],atol=1.e-5)
        fac,t,_=fitdata(f)
        fac.dxy+=fac.solve(t,verbose=True)[0]
        assert abs(fac.solve(t)[0])<.022
print('Trajectory check, 481 draws per image')
print(grid.groupby('key').fraction.agg(['min','max']).round(5))
comp=read('compact_controls')
assert len(comp)==640
summary=compare.merge(comp.groupby(['key','fs','branch']).agg(low=('pair','min'),high=('pair','max'),median=('pair','median'),null_median=('null','median')).reset_index())
assert ((summary[summary.fs==.13].target>=summary[summary.fs==.13].low)&(summary[summary.fs==.13].target<=summary[summary.fs==.13].high)).all()
assert (summary[summary.fs>.13].target<summary[summary.fs>.13].low).all()
print('Relative pixel RMS reduction for fixed models')
print(summary.round(4).to_string(index=False))
print('Offline replay passed')
