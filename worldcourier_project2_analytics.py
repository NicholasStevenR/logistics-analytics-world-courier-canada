# WorldCourierCanada - Project 2 Chart (Pair , Seed )
# Freight Forwarding Analytics Portfolio - Nicholas Steven
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, os

SEED = 
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
rng = np.random.default_rng(SEED)
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
x = np.arange(24)
ax1.bar(x, rng.uniform(50,150,24), color=TEAL, alpha=0.8)
ax1.set_title("Chart Pair  - Series 1 (Seed )", color=NAVY, fontsize=11)
ax2.plot(x, rng.uniform(50,150,24), color=NAVY, linewidth=2)
ax2.set_title("Chart Pair  - Series 2 (Seed )", color=NAVY, fontsize=11)
plt.tight_layout(); plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY); plt.close()
print(f"Saved: {out}")
