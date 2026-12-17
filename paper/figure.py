"""CC0 1.0. Effects of measurement resolution on the six-level example."""
from memory import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
ink='#17323C'; pine='#006D67'; rust='#A43E1A'
plt.rcParams.update({'font.size':9,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':ink,'xtick.color':ink,'ytick.color':ink,'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.25,2.65),gridspec_kw={'width_ratios':[1,1.16]})
d,X,U,w,c=modes(6)
x=np.geomspace(1e-5,6,800)
for rate in d[1:]:
 col=pine if rate==d[1] else rust if rate==d[-1] else '#b9c8cc'
 ax.plot(x,np.exp(-x*rate),color=col,lw=1.9 if col!='#b9c8cc' else .7)
ax.set_yscale('log');ax.set_xscale('log')
ax.set_ylim(1e-4,1.25);ax.set_xlim(1e-5,6)
ax.set_xticks([.0001,.01,1],['0.0001','0.01','1']);ax.set_yticks([1,.01,.0001],['1','0.01','0.0001'])
ax.axhline(.001,color=ink,ls=':',lw=.75)
ax.text(.00007,.00028,'Fast',color=rust)
ax.text(.19,.03,'Slow',color=pine)
ax.set_xlabel('Age in outer clock units')
ax.set_title('Fraction of a mode left',loc='left',fontweight='bold',color=ink,fontsize=10)
t,h=filt(6,0)
for i,e in enumerate([.001,.0001,.00001,0]):
 er=e*sum(abs(h))*c
 a=max(0,log(w[:-2].min()/(.05+er))/d[1])
 b=log(w[:-2].max()/(.05-er))/d[1] if er<.05 else 2.51
 col=rust if i==0 else pine
 bx.plot([a,b],[i,i],lw=2,color=col)
 bx.scatter([a,b],[i,i],s=15,color=col,marker="o")
 if not i:bx.annotate('',xy=(2.68,0),xytext=(2.4,0),arrowprops={'color':rust,'arrowstyle':'->','lw':2})
bx.set_xlim(.58,2.77);bx.set_ylim(-.6,3.6);bx.set_xticks([1,1.5,2,2.5]);bx.set_yticks([0,1,2,3],['0.001','0.0001','0.00001','Exact'])
bx.set_title('Ages consistent with the bound',loc='left',fontweight='bold',color=ink,fontsize=10)
bx.set_xlabel('Age in outer clock units')
for a in (ax,bx):
 a.spines[['top','right']].set_visible(False);a.minorticks_off()
fig.tight_layout(pad=.7,w_pad=1.3)
fig.savefig('Fading.pdf',metadata={'CreationDate':None,'ModDate':None,'Creator':None})
fig.savefig('fading.png',dpi=130)
