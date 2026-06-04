import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 5056
OUT = os.path.join(os.path.dirname(__file__), "chart_p1.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE = "#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng = np.random.default_rng(SEED)

months = np.arange(1, 25)
labels = [f"M{m}" for m in months]
completeness = {
    "DB2":        np.clip(92 + rng.normal(0, 1.5, 24), 85, 99.9),
    "Oracle":     np.clip(88 + rng.normal(0, 2.0, 24), 82, 99),
    "SQL Server": np.clip(95 + rng.normal(0, 1.0, 24), 90, 99.9),
    "Siebel":     np.clip(83 + rng.normal(0, 2.5, 24), 75, 97),
}
total_jobs = rng.integers(140, 180, 24)
failed     = rng.integers(2, 12, 24)
success_rate = (total_jobs - failed) / total_jobs * 100

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 4), dpi=150, sharex=False)
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)

colors_map = [NAVY, TEAL, AMBER, SLATE]
for i, (src, vals) in enumerate(completeness.items()):
    ax1.plot(months, vals, color=colors_map[i], linewidth=1.4, label=src,
             marker="s" if i%2==0 else "^", markersize=3)
ax1.axhline(95, color=RED, linewidth=1, linestyle="--", label="SLA Threshold (95%)")
ax1.set_title("Data Completeness % by Source Database -- 24 Months", fontsize=9, color=NAVY, pad=4)
ax1.set_ylabel("Completeness (%)", fontsize=8); ax1.legend(fontsize=7, framealpha=0.5, ncol=3)
ax1.set_ylim(70, 102); ax1.tick_params(labelsize=7)
ax1.set_xticks(months[::3]); ax1.set_xticklabels(labels[::3], fontsize=7); ax1.set_xlim(1, 24)

ax2.bar(months, success_rate, color=TEAL, alpha=0.75, width=0.6, label="ETL Success Rate")
ax2.bar(months, (failed/total_jobs)*100, bottom=success_rate, color=RED, alpha=0.75, width=0.6, label="Failure Rate")
ax2.axhline(98, color=AMBER, linewidth=1.2, linestyle="--", label="Target (98%)")
ax2.set_title("ETL Pipeline Success vs Failure Rate (%)", fontsize=9, color=NAVY, pad=4)
ax2.set_ylabel("Rate (%)", fontsize=8); ax2.set_xlabel("Month", fontsize=8)
ax2.legend(fontsize=7, framealpha=0.5, ncol=3); ax2.tick_params(labelsize=7)
ax2.set_xticks(months[::3]); ax2.set_xticklabels(labels[::3], fontsize=7)
ax2.set_xlim(0.5, 24.5); ax2.set_ylim(80, 102)

plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches="tight")
plt.close()
print("Saved", OUT)
