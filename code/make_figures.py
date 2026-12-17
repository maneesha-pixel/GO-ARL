"""Figures for the GO-ARL manuscript, plotted directly from the values reported in its tables."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os

os.makedirs("figs", exist_ok=True)
plt.rcParams.update({
    "font.family": "Liberation Serif", "font.size": 9, "axes.titlesize": 9.5,
    "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#666666", "axes.linewidth": 0.6,
    "xtick.color": "#444444", "ytick.color": "#444444",
    "grid.color": "#e3e3e3", "grid.linewidth": 0.6, "savefig.dpi": 400, "mathtext.fontset": "stix",
})
BLUE, ORANGE, AQUA, GREY, INK, INK2 = "#257de0", "#f47230", "#00b894", "#9a9a9a", "#191919", "#666666"


def save(fig, name):
    fig.savefig(f"figs/{name}.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------- Fig. 1: framework ----------------
def box(ax, x, y, w, h, title, lines, fc, ec):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
                                fc=fc, ec=ec, lw=1.0))
    ax.text(x + w / 2, y + h - 0.045, title, ha="center", va="top", fontsize=9.5, weight="bold", color=INK)
    for i, ln in enumerate(lines):
        ax.text(x + 0.02, y + h - 0.12 - i * 0.068, ln, ha="left", va="top", fontsize=7.6, color=INK)


def arrow(ax, p, q, text=None, off=(0, 0.03), rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, lw=1.0, color=INK2,
                                 connectionstyle=f"arc3,rad={rad}"))
    if text:
        ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], text, ha="center",
                va="bottom", fontsize=7.6, color=INK2, style="italic")


fig, ax = plt.subplots(figsize=(7.2, 3.9))
ax.set_xlim(0, 1.5); ax.set_ylim(0, 1.0); ax.axis("off")
box(ax, 0.01, 0.30, 0.43, 0.66, "Goal and Domain Layer",
    ["Learner goal G (e.g., Data Scientist)", r"Competencies $k$, weights $w_k$ ($\Sigma w_k=1$)",
     r"Targets $R_k = 0.70$", "Course catalogue (title, description)", r"Coverage cov$(c,k)$: keyword, TF–IDF",
     r"Prerequisite sets Pre$(c)$", r"$\rightarrow$ graph KG = $(V, E)$"], "#eaf3fc", BLUE)
box(ax, 0.53, 0.30, 0.43, 0.66, "Graph Data Science Layer",
    ["Goal-anchored Personalized PageRank", "Betweenness, Katz, HITS authority", r"Louvain communities, modularity $Q$",
     r"Normalized Laplacian ($\lambda_2$, gap)", "Prerequisite-threshold sweep", r"Feasible action set $A_t$ (mask)",
     r"$\rightarrow$ bottleneck diagnostics"], "#fdeee6", ORANGE)
box(ax, 1.05, 0.30, 0.43, 0.66, "Adaptive RL Policy Layer",
    [r"MDP $\mathcal{M} = (S, A, P, R, \gamma)$", "State: top-2 gaps + GAS bin", r"Tabular Q-learning ($\leq$360 states)",
     r"Linear FA: $Q_\theta(s,a)=\theta^{\top}\phi(s,a)$", "Reward: goal progress, knowledge", "  gain, assessment, time, redundancy",
     r"$\rightarrow$ next feasible course $a_t$"], "#e3f7f1", AQUA)
arrow(ax, (0.44, 0.40), (0.53, 0.40), "KG", off=(0, 0.015))
arrow(ax, (0.96, 0.40), (1.05, 0.40), r"$A_t$", off=(0, 0.015))
# simulator
ax.add_patch(FancyBboxPatch((0.33, 0.02), 0.84, 0.18, boxstyle="round,pad=0.01,rounding_size=0.02",
                            fc="#f4f4f4", ec=GREY, lw=1.0))
ax.text(0.75, 0.165, "Learner simulator / learner", ha="center", va="top", fontsize=9.5, weight="bold", color=INK)
ax.text(0.75, 0.095, r"Assessment $A_t$ $\rightarrow$ mastery update $\Delta M_k$ $\rightarrow$ GAS$_{t+1}$; stop if GAS $\geq \tau_G$, $A_t=\emptyset$ or $t=T_{max}$",
        ha="center", va="top", fontsize=8.2, color=INK)
arrow(ax, (1.27, 0.30), (1.10, 0.20), r"recommend $a_t$", off=(0.07, -0.01))
arrow(ax, (0.40, 0.20), (0.22, 0.30), r"update $M_t$", off=(-0.07, -0.01))
save(fig, "fig1_framework")

# ---------------- Fig. 2: graph schema + per-competency degree ----------------
comps = ["Machine Learning", "Data Analysis", "Python", "Statistics", "Mathematics", "Data Management",
         "SQL Database", "Programming", "Deep Learning", "Data Visualization"]
w = [0.15, 0.12, 0.12, 0.12, 0.08, 0.07, 0.10, 0.08, 0.08, 0.08]
cov = [10, 10, 9, 7, 6, 6, 4, 5, 5, 5]
pre = [7, 4, 8, 9, 7, 4, 3, 3, 2, 2]
assert sum(cov) == 67 and sum(pre) == 49 and abs(sum(w) - 1) < 1e-9

fig = plt.figure(figsize=(7.2, 3.3))
axa = fig.add_axes([0.0, 0.0, 0.40, 1.0]); axa.axis("off"); axa.set_xlim(0, 1); axa.set_ylim(0, 1)
def node(ax, x, y, r, fc, label, sub):
    ax.add_patch(plt.Circle((x, y), r, fc=fc, ec="white", lw=1.5))
    ax.text(x, y, label, ha="center", va="center", color="white", fontsize=9, weight="bold")
    ax.text(x + r + 0.04, y, sub, ha="left", va="center", fontsize=8, color=INK)
node(axa, 0.18, 0.86, 0.065, INK2, "G", "Goal node (1)")
node(axa, 0.18, 0.50, 0.075, BLUE, "K", "Competency nodes (10)")
node(axa, 0.18, 0.14, 0.075, ORANGE, "C", "Course nodes (40)")
axa.add_patch(FancyArrowPatch((0.18, 0.79), (0.18, 0.58), arrowstyle="-|>", mutation_scale=10, color=INK2, lw=1))
axa.text(0.04, 0.685, "importance\n$w_k$ (10)", ha="center", va="center", fontsize=7.6, color=INK2)
axa.add_patch(FancyArrowPatch((0.13, 0.21), (0.13, 0.43), arrowstyle="-|>", mutation_scale=10, color=ORANGE, lw=1,
                              connectionstyle="arc3,rad=-0.4"))
axa.text(0.00, 0.32, "coverage\ncov(c,k) (67)", ha="left", va="center", fontsize=7.6, color=INK)
axa.add_patch(FancyArrowPatch((0.23, 0.43), (0.23, 0.21), arrowstyle="-|>", mutation_scale=10, color=BLUE, lw=1,
                              connectionstyle="arc3,rad=-0.4"))
axa.text(0.36, 0.32, "prerequisite\n$k \in$ Pre$(c)$ (49)", ha="left", va="center", fontsize=7.6, color=INK)
axa.text(0.0, 0.99, "(a) Node and edge types (counts)", fontsize=9, weight="bold", va="top")

axb = fig.add_axes([0.53, 0.12, 0.45, 0.76])
order = list(range(10))[::-1]
y = range(10)
h = 0.38
axb.barh([i + h / 2 for i in y], [cov[j] for j in order], height=h, color=ORANGE, label="Coverage courses (in-degree)")
axb.barh([i - h / 2 for i in y], [pre[j] for j in order], height=h, color=BLUE, label="Prerequisite out-degree")
axb.set_yticks(list(y)); axb.set_yticklabels([f"{comps[j]} ({w[j]:.2f})" for j in order])
axb.set_xlabel("Number of edges"); axb.xaxis.grid(True); axb.set_axisbelow(True)
axb.legend(frameon=False, fontsize=7.6, loc="upper center", bbox_to_anchor=(0.45, -0.13), ncol=2)
axb.set_title(r"(b) Competency degree profile (weight $w_k$ in brackets)", loc="left", weight="bold", fontsize=9)
save(fig, "fig2_graph")

# ---------------- Fig. 3: centrality small multiples ----------------
ppr = [0.0686, 0.0591, 0.0582, 0.0532, 0.0421, 0.0387, 0.0378, 0.0346, 0.0340, 0.0332]
btw = [0.3624, 0.1665, 0.2039, 0.1439, 0.1645, 0.1612, 0.0686, 0.0776, 0.0400, 0.0416]
katz = [0.4849, 0.3338, 0.3326, 0.2210, 0.1684, 0.1827, 0.0749, 0.0756, 0.2264, 0.1930]
hits = [0.1937, 0.2142, 0.1771, 0.0727, 0.0589, 0.0825, 0.0144, 0.0509, 0.0370, 0.0986]
fig, axs = plt.subplots(1, 4, figsize=(7.2, 3.0), sharey=True)
for a, vals, t in zip(axs, [ppr, btw, katz, hits], ["Goal-anchored PPR", "Betweenness", "Katz", "HITS authority"]):
    v = [vals[j] for j in order]
    top = max(vals)
    a.barh(list(y), v, height=0.62, color=[ORANGE if x == top else BLUE for x in v])
    for i, x in enumerate(v):
        a.text(x + top * 0.03, i, f"{x:.3f}", va="center", fontsize=6.8, color=INK2)
    a.set_title(t); a.set_xlim(0, top * 1.38); a.xaxis.grid(True); a.set_axisbelow(True)
    a.tick_params(axis="x", labelsize=7)
axs[0].set_yticks(list(y)); axs[0].set_yticklabels([comps[j] for j in order])
fig.tight_layout(w_pad=0.6)
save(fig, "fig3_centrality")

# ---------------- Fig. 4: threshold sweep ----------------
tau = [0.25, 0.30, 0.35, 0.40, 0.45, 0.50]
gar = [0.996, 0.980, 0.950, 0.876, 0.748, 0.592]
blk = [0.2, 0.8, 2.2, 10.0, 24.0, 38.8]
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.7))
for a, vals, lab, fmt in [(axs[0], gar, "Goal-achievement rate (GAR)", "{:.3f}"),
                          (axs[1], blk, "Blocked learners (%)", "{:.1f}")]:
    a.axvline(0.40, color=GREY, ls="--", lw=0.8)
    a.plot(tau, vals, color=BLUE, lw=2, marker="o", ms=5, markeredgecolor="white", markeredgewidth=1)
    for x, v in zip(tau, vals):
        a.annotate(fmt.format(v), (x, v), textcoords="offset points", xytext=(-6, 6) if a is axs[1] else (6, 5),
                   ha="right" if a is axs[1] else "left", fontsize=7.2, color=INK2)
    a.set_xlabel(r"Prerequisite mastery threshold $\tau$"); a.set_ylabel(lab); a.yaxis.grid(True); a.set_axisbelow(True)
    a.set_xticks(tau)
axs[0].set_ylim(0.5, 1.03); axs[1].set_ylim(-2, 45); axs[1].set_xlim(0.215, 0.52)
axs[0].text(0.405, 0.53, r"default $\tau = 0.40$", fontsize=7.4, color=INK2)
axs[0].set_title("(a) Goal attainment", loc="left", weight="bold"); axs[1].set_title("(b) Learner blocking", loc="left", weight="bold")
fig.tight_layout()
save(fig, "fig4_sweep")

# ---------------- Fig. 5: benchmark ----------------
methods = ["Random (no mask)", "Random (feasible)", "Popularity", "Content-based (TF–IDF)",
           "Prerequisite rule", "Greedy coverage × gap", "GO-ARL (tabular)", "GO-ARL-FA (linear)"]
g = [(0.616, 0.605, 0.627), (0.791, 0.784, 0.798), (0.808, 0.802, 0.814), (0.859, 0.853, 0.865),
     (0.865, 0.859, 0.871), (0.866, 0.860, 0.872), (0.857, 0.850, 0.863), (0.865, 0.859, 0.871)]
s = [(17.05, 16.97, 17.12), (15.99, 15.92, 16.06), (16.73, 16.67, 16.79), (13.45, 13.38, 13.52),
     (11.12, 11.04, 11.19), (10.93, 10.84, 11.01), (13.53, 13.45, 13.61), (11.00, 10.92, 11.08)]
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), sharey=True)
yy = list(range(len(methods)))[::-1]
for a, data, lab in [(axs[0], g, "GAR (higher is better)"), (axs[1], s, "Steps to goal (lower is better)")]:
    for i, (m, lo, hi) in enumerate(data):
        c = ORANGE if i >= 6 else BLUE
        a.plot([lo, hi], [yy[i], yy[i]], color=c, lw=1.6)
        a.plot(m, yy[i], "o", color=c, ms=6, markeredgecolor="white", markeredgewidth=1)
        a.text(hi + (0.008 if a is axs[0] else 0.15), yy[i], f"{m:.3f}" if a is axs[0] else f"{m:.2f}",
               va="center", fontsize=7.2, color=INK2)
    a.set_xlabel(lab); a.xaxis.grid(True); a.set_axisbelow(True)
axs[0].axvline(0.866, color=GREY, ls=":", lw=0.8)
axs[0].set_xlim(0.59, 0.92); axs[1].set_xlim(10.3, 18.2)
axs[0].set_yticks(yy); axs[0].set_yticklabels(methods)
axs[0].set_title("(a) Goal-achievement rate", loc="left", weight="bold")
axs[1].set_title("(b) Steps to goal", loc="left", weight="bold")
fig.text(0.99, 0.005, "Dots: mean over 30 seeds; lines: 95% bootstrap CI. Orange: GO-ARL variants.",
         ha="right", fontsize=7, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
save(fig, "fig5_benchmark")

# ---------------- Fig. 6: ablation ----------------
abl = ["GO-ARL (full)", "Without prerequisite mask", "Correctness-only reward", "Knowledge-gain-only reward",
       "Without goal-progress term", "Without redundancy penalty"]
ag = [(0.857, 0.850, 0.863), (0.931, 0.924, 0.938), (0.727, 0.717, 0.738), (0.841, 0.833, 0.849),
      (0.823, 0.815, 0.831), (0.851, 0.845, 0.858)]
pvr = [1.000, 0.695, 1.000, 1.000, 1.000, 1.000]
fig, a = plt.subplots(figsize=(7.2, 2.6))
yy = list(range(len(abl)))[::-1]
a.axvline(0.857, color=GREY, ls="--", lw=0.8)
for i, (m, lo, hi) in enumerate(ag):
    c = ORANGE if i == 0 else (GREY if i == 1 else BLUE)
    a.plot([lo, hi], [yy[i], yy[i]], color=c, lw=1.6)
    a.plot(m, yy[i], "o", color=c, ms=6, markeredgecolor="white", markeredgewidth=1)
    d = "" if i == 0 else f"  ({(m - 0.857) * 100:+.1f} pp)"
    left = i in (3, 4, 5)
    a.text(lo - 0.004 if left else hi + 0.004, yy[i], f"{m:.3f}{d}" + ("   PVR = 0.695" if i == 1 else ""),
           va="center", ha="right" if left else "left", fontsize=7.4, color=INK2)
a.set_yticks(yy); a.set_yticklabels(abl); a.set_xlim(0.70, 1.02)
a.set_xlabel("GAR (mean over 30 seeds, 95% bootstrap CI)"); a.xaxis.grid(True); a.set_axisbelow(True)
save(fig, "fig6_ablation")

# ---------------- Fig. 7: live-API runs ----------------
runs = [("Run A", 0.530, 0.710, 20, r"did not cross; uncapped $\Delta K$ rewarded redundant items"),
        ("Run B", 0.651, 0.803, 17, r"6/10 competencies $< R_k$; all items were OpenAlex works"),
        ("Run C", 0.739, 0.809, 3, r"9/10 competencies $< R_k$; no SQL or prerequisite data")]
fig, a = plt.subplots(figsize=(7.2, 2.2))
a.axvline(0.80, color=GREY, ls="--", lw=0.8)
a.text(0.803, 2.5, r"$\tau_G = 0.80$", fontsize=7.4, color=INK2)
for i, (r, s0, s1, st, note) in enumerate(runs):
    yv = 2 - i
    a.add_patch(FancyArrowPatch((s0, yv), (s1, yv), arrowstyle="-|>", mutation_scale=11, lw=1.6,
                                color=ORANGE if s1 >= 0.80 else BLUE))
    a.plot(s0, yv, "o", color=GREY, ms=5)
    a.text(s0, yv + 0.2, f"{s0:.3f}", ha="center", fontsize=7, color=INK2)
    a.text(min(s1, 0.792), yv - 0.36, f"{s1:.3f} ({st} steps)", ha="right", fontsize=7, color=INK2)
    a.text(0.83, yv, note, va="center", fontsize=7.4, color=INK)
a.set_yticks([2, 1, 0]); a.set_yticklabels([r[0] for r in runs]); a.set_ylim(-0.6, 2.75)
a.set_xlim(0.50, 1.17); a.set_xticks([0.5, 0.6, 0.7, 0.8])
a.set_xlabel("Goal achievement score (GAS): start → final"); a.spines["left"].set_visible(False)
save(fig, "fig7_liveapi")
print(sorted(os.listdir("figs")))
