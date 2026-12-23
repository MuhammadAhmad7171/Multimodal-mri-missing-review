from pathlib import Path
import numpy as np, matplotlib.pyplot as plt,csv
root=Path(__file__).resolve().parent
r=list(csv.reader(open(root/'sequence_scores.csv')))[1:]
x=np.array([row[4:] for row in r],float)
plt.rcParams.update({'pdf.fonttype':42,'font.size':9})
f,axs=plt.subplots(1,2,figsize=(8.4,2.65),sharey=True)
for j,ax in enumerate(axs):
 ax.axvline(0,color='0.45',lw=.7)
 for i,(m,c,l) in enumerate(zip('os^',['#00659c','#b74603','#008071'],['ET','TC','WT'])):
  ax.scatter(x[:,i]-x[:,3+3*j+i],np.arange(6)+.18*(i-1),marker=m,color=c,s=23,label=l,zorder=3)
 ax.set_yticks(range(6),[row[0] for row in r])
 ax.set_ylim(5.5,-.5)
 ax.set_title(['Without T1c','Without FLAIR'][j],fontsize=10)
 ax.grid(axis='x',color='.9')
 ax.set_xlabel('Dice loss (percentage points)')
 ax.spines[['top','right','left']].set_visible(False)
 ax.tick_params(length=0,pad=4)
f.legend(*axs[0].get_legend_handles_labels(),ncol=3,loc='lower center',frameon=False)
f.tight_layout(rect=(0,.09,1,1))
f.savefig(root.parent/'loss.pdf',bbox_inches='tight')
