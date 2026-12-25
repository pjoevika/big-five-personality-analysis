"""Build an aggregate chart from the independently audited CCA table."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
data = pd.read_csv(root/'results/cca_validation.csv').head(3)
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=180)
x = np.arange(3)
keys = ['discovery_correlation','fixed_validation_correlation','refit_validation_correlation']
labels = ['Discovery','Held-out, fixed directions','Validation refit']
colors = ['#2F5C75','#54877E','#C08B52']
for i, (key, label, color) in enumerate(zip(keys, labels, colors)):
    vals = data[key].to_numpy()
    bars = ax.bar(x+(i-1)*.23, vals, width=.21, label=label, color=color)
    for b,v in zip(bars, vals):
        ax.text(b.get_x()+b.get_width()/2,v+.018,f'{v:.4f}',ha='center',va='bottom',fontsize=9)
ax.set_xticks(x, ['CCA 1','CCA 2','CCA 3'])
ax.set_ylim(0,1.04)
ax.set_ylabel('Canonical correlation')
ax.set_title('Leading canonical associations remain stable in held-out respondents',loc='left',fontsize=14,pad=16,weight='bold')
ax.legend(loc='upper center',bbox_to_anchor=(.5,-.12),ncol=3,frameon=False,fontsize=10)
ax.spines[['top','right']].set_visible(False)
ax.grid(axis='y',alpha=.15)
ax.set_axisbelow(True)
fig.text(.11,.025,'Discovery n = 101,771  |  Validation n = 43,617; internal split of the same dataset.',fontsize=9,color='#475569')
fig.subplots_adjust(left=.11,right=.98,bottom=.22,top=.88)
fig.savefig(root/'assets/figures/cca-validation.png',bbox_inches='tight',facecolor='white')
