"""Original mathematical diagram. CC0 1.0."""
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
ink='#17323C'; pine='#006D67'; rust='#A43E1A'
plt.rcParams.update({'font.size':10,'text.color':ink,'pdf.fonttype':42})
fig=plt.figure(figsize=(7.3,1.45))
ax=fig.add_axes([0,0,1,1]);ax.axis('off')
ax.set_xlim(0,10);ax.set_ylim(0,2)
def arrow(a,b,col=ink,lw=1.1,bend=0):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=10,color=col,lw=lw,connectionstyle='arc3,rad='+str(bend),shrinkA=0,shrinkB=0))
for i,x in enumerate([1.15,3.7,6.25,8.8]):
    col=pine if i<3 else rust
    ax.add_patch(FancyBboxPatch((x-.925,.72),1.85,.76,boxstyle='round,pad=.07,rounding_size=.09',facecolor='#ECF5F2' if i<3 else '#FFF1E7',edgecolor=col,lw=1))
    ax.text(x,1.80,['Rate 64','Rate 16','Rate 4','Rate 1   /   newest'][i],ha='center',va='center',color=col,weight='bold',fontsize=9)
    ax.text(x-.54,1.10,'S',ha='center',va='center',weight='bold',color=col,fontsize=12)
    ax.text(x+.54,1.10,'M',ha='center',va='center',weight='bold',color=col,fontsize=12)
    arrow((x-.30,1.18),(x+.30,1.18),col)
    arrow((x+.30,1.02),(x-.30,1.02),col)
    if i<3:arrow((x+1,.98),(x+1.5,.98))
ax.plot([8.8,8.8,1.15],[.65,.26,.26],lw=1.1,c=ink)
arrow((1.15,.26),(1.15,.63))
ax.text(4.98,.26,'  Return flow from the newest level  ',ha='center',va='center',fontsize=9.6,bbox={'facecolor':'white','edgecolor':'none','pad':1})
fig.savefig('Ring.pdf',metadata={'Creator':None,'CreationDate':None,'ModDate':None})
fig.savefig('Ring.png',dpi=135)
