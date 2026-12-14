"""Build paper figures from the saved, audited results; no model inference."""
from pathlib import Path
import os
os.environ.setdefault('MPLCONFIGDIR', '/tmp/agent-eval-report-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / 'results'
OUT = HERE / 'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})

def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / f'{name}.png', dpi=220, bbox_inches='tight')
    fig.savefig(OUT / f'{name}.pdf', bbox_inches='tight')
    plt.close(fig)

r = pd.read_csv(RESULTS / 'rq3_validity.csv').set_index('metric')
metrics = ['llm_holistic', 'outcome_f1', 'outcome_correct', 'b_composite', 'redundant_calls', 'gold_evidence_recall']
names = ['LLM holistic', 'Answer token F1', 'Judge correctness', 'Process composite', 'Fewer redundant calls', 'Gold-evidence recall']
x = r.loc[metrics]
fig, ax = plt.subplots(figsize=(7.3, 3.0))
y = list(range(len(metrics)))
ax.errorbar(x.spearman_rho_vs_human, y, xerr=[x.spearman_rho_vs_human-x.ci_lo, x.ci_hi-x.spearman_rho_vs_human], fmt='o', color='#176b87', capsize=3)
ax.set_yticks(y, names)
ax.invert_yaxis()
ax.set_xlim(0, 1)
ax.set_xlabel('Spearman correlation with human process score (95% question-cluster CI)')
ax.grid(axis='x', alpha=.2)
save(fig, 'rq3_validity')

r = pd.read_csv(RESULTS / 'rq4_passk.csv').set_index('config_id')
fig, ax = plt.subplots(figsize=(7.0, 3.15))
colors = ['#3877a8', '#bd651c', '#26856b']
for size, color in zip(['1.7b','4b','8b'], colors):
    for mode, style in [('nothink','-'),('think','--')]:
        row = r.loc[f'react-qwen3-{size}-{mode}']
        label = f'{size.upper()} '+('NT' if mode=='nothink' else 'T')
        ax.plot([1,2,3],[100*row[f'pass^{k}'] for k in [1,2,3]],style,marker='o',color=color,label=label)
ax.set_xticks([1,2,3])
ax.set_ylim(0,80)
ax.set_xlabel('Number of attempts that must all succeed (k)')
ax.set_ylabel('All-attempt success (%)')
ax.grid(alpha=.2)
ax.legend(ncol=3, loc='lower center', bbox_to_anchor=(0.5, 1.01), frameon=False)
save(fig, 'rq4_reliability')
