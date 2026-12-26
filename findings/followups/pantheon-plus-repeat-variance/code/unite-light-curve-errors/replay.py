"""Lightweight replay of the flagged rows and charts. audit.py checks the entire population."""
from audit import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from io import BytesIO
assets=HERE.parents[1]/'assets'/HERE.name
ink='#0b1b2a';w='#f4f3e9';dim='#a7bdcf';aqua='#6fe4ce';gold='#ffac69'
def start(name,subtitle):
    fig=plt.figure(figsize=(8,7.6),facecolor=ink)
    fig.text(.065,.934,'TYPE Ia SUPERNOVAE     /     UNITE     +     PANTHEON⁺',fontsize=11,color=aqua,weight='bold')
    fig.text(.065,.847,name,fontsize=23,color=w,weight='bold')
    fig.text(.065,.798,subtitle,fontsize=12,color=dim)
    return fig
def save(fig,name):
    b=BytesIO();fig.savefig(b,format='png',dpi=140)
    assets.mkdir(parents=True,exist_ok=True)
    Image.open(b).convert('RGB').save(assets/(name+'.webp'),quality=90)
    plt.close(fig)
def main():
    d=pd.read_csv(HERE/'flagged.csv',dtype={'CID':str})
    counts=pd.read_csv(HERE/'counts.csv').set_index('release')
    F=pd.read_csv(HERE/'fits.csv')
    for k,t in d.groupby('release'):
        t=t.copy()
        if k=='Pantheon+':t=t.drop(columns=['released_raw','lens','err_before','err_after'])
        if k=='Unite':t['MUERR_RAW']=t.released_raw**.5
        check,c,_=audit(t,k)
        for f in ('pair','eigen_min','var_direct','var_repaired'):
            assert np.allclose(check[f],t[f],atol=1e-9)
        for f in ('indefinite','bad_pair','robust_total','negative'):
            assert counts.loc[k,f]==c[f]
    print('ΔΩm',np.diff(F.omega_m)[0])
    d=d[d.release=='Unite'].sort_values('err_before')
    fig=start('Where the error bars change','33 light-curve fits   ·   One line per supernova   ·   Smaller is closer')
    ax=fig.add_axes([.12,.206,.825,.5],facecolor=ink)
    ax.set_xscale('log')
    y=np.arange(len(d))
    ax.hlines(y,d.err_after,d.err_before,color='#56758a',lw=1.2)
    for col,cl in [('err_before',gold),('err_after',aqua)]:
        ax.scatter(d[col],y,c=cl,s=25)
    ax.tick_params(colors=dim,labelsize=11);ax.spines[:].set_visible(False)
    ax.set_yticks([0,8,16,24,32],labels=[1,9,17,25,33]);ax.set_ylim(-1,33)
    ax.set_xlim(1e-7,3);ax.grid(axis='x',alpha=.14)
    ax.set_xlabel('Absolute difference from released raw variance  (mag²)',color=w,fontsize=12)
    fig.text(.12,.736,'●   With safeguard',color=aqua,weight='bold',fontsize=13)
    fig.text(.61,.736,'●   Direct calculation',color=gold,weight='bold',fontsize=13)
    fig.text(.065,.048,'The median difference falls from 0.00509 to 0.0000242 mag².',color=w,fontsize=13)
    save(fig,'changes')
    fig=start('An impossible correlation','Unite 1305308   ·   Brightness, stretch and color   ·   z = 0.690')
    t=d.iloc[-1]
    scale=-2.5/np.log(10)/t.x0
    M=np.array([[(scale*t.x0ERR)**2,t.COV_x1_x0*scale,t.COV_c_x0*scale],
                [t.COV_x1_x0*scale,t.x1ERR**2,t.COV_x1_c],[t.COV_c_x0*scale,t.COV_x1_c,t.cERR**2]])
    e,V=np.linalg.eigh(M)
    for idx,(label,C) in enumerate([('As tabulated',M),('After safeguard',(V*np.maximum(e,.0001))@V.T)]):
        s=np.sqrt(np.diag(C));R=C/np.outer(s,s)
        ax=fig.add_axes([.095+.48*idx,.278,.365,.385])
        palette=LinearSegmentedColormap.from_list('scale',['#a6563c','#193042','#05776f'])
        ax.imshow(R,cmap=palette,vmin=-1,vmax=1)
        for i in range(3):
            for j in range(3):
                q=R[i,j]
                if abs(q)>1.00001:
                    ax.add_patch(plt.Rectangle((j-.5,i-.5),1,1,color='#a63d26'))
                ax.text(j,i,f'{q:.4f}' if idx and i!=j else (f'{q:.2f}' if abs(q)<2 else f'{q:.1f}'),ha='center',va='center',color='white',fontsize=12 if idx else 15,weight="bold")
        ax.set_xticks(range(3),['mB','x1','c']);ax.set_yticks(range(3),['mB','x1','c'])
        ax.tick_params(colors=dim,labelsize=12,length=0,pad=7);ax.spines[:].set_visible(False)
        ax.set_title(label,fontsize=16,color=[gold,aqua][idx],pad=15,weight='bold')
    fig.text(.065,.143,'Valid correlations lie between −1 and +1.',color=w,fontsize=16,weight='bold')
    fig.text(.065,.067,'Red cells exceed that range. The safeguard changes the fit covariance.\nThe released distance likelihood is evaluated separately.',color=dim,fontsize=12,linespacing=1.5)
    save(fig,'matrix')
if __name__=='__main__':main()
