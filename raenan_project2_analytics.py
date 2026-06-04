import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 5057
OUT = os.path.join(os.path.dirname(__file__), "chart_p2.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE = "#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng = np.random.default_rng(SEED)

months = np.arange(1, 25)
labels = [f"M{m}" for m in months]
query_time_db2    = np.clip(1.8 + rng.normal(0, 0.15, 24), 1.2, 2.8)
query_time_oracle = np.clip(2.1 + rng.normal(0, 0.2, 24),  1.5, 3.2)
sp_success = rng.integers(800, 1200, 24)
sp_errors  = rng.integers(5, 40, 24)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 4), dpi=150, sharex=False)
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)

ax1.plot(months, query_time_db2, color=NAVY, linewidth=1.5, label="DB2 Avg Query (sec)", marker="o", markersize=3)
ax1.plot(months, query_time_oracle, color=TEAL, linewidth=1.5, label="Oracle Avg Query (sec)", marker="s", markersize=3)
ax1.axhline(2.0, color=AMBER, linewidth=1.2, linestyle="--", label="SLA Target (2.0s)")
ax1.set_title("Database Query Performance -- Average Response Time (sec)", fontsize=9, color=NAVY, pad=4)
ax1.set_ylabel("Response Time (s)", fontsize=8); ax1.legend(fontsize=7, framealpha=0.5)
ax1.tick_params(labelsize=7); ax1.set_xticks(months[::3]); ax1.set_xticklabels(labels[::3], fontsize=7)
ax1.set_xlim(1, 24)

width = 0.4
ax2.bar(months - 0.2, sp_success, width=width, color=TEAL, alpha=0.8, label="Proc Executions (Success)")
ax2.bar(months + 0.2, sp_errors,  width=width, color=RED,  alpha=0.8, label="Proc Errors")
ax2.set_title("Stored Procedure Execution Volume -- Success vs Errors", fontsize=9, color=NAVY, pad=4)
ax2.set_ylabel("Count", fontsize=8); ax2.set_xlabel("Month", fontsize=8)
ax2.legend(fontsize=7, framealpha=0.5); ax2.tick_params(labelsize=7)
ax2.set_xticks(months[::3]); ax2.set_xticklabels(labels[::3], fontsize=7)
ax2.set_xlim(0.5, 24.5)

plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches="tight")
plt.close()
print("Saved", OUT)
