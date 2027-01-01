"""Google Play Store Analysis — upgraded charts (2026 genre summary).

Data: Fliar Research, Google Play Apps 2026 (Zenodo, CC BY-NC 4.0),
apps with 1,000+ installs. Aggregates transcribed in data/genre_summary_2026.csv.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("data/genre_summary_2026.csv")
df["million_install_rate_pct"] = df["apps_1m_plus"] / df["apps"] * 100

plt.rcParams.update({"figure.facecolor": "#0b1020", "axes.facecolor": "#0b1020",
                     "text.color": "white", "axes.labelcolor": "white",
                     "xtick.color": "white", "ytick.color": "white",
                     "axes.edgecolor": "#445"})

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Google Play Store 2026 — where apps win", fontsize=15, fontweight="bold")

top = df.nlargest(8, "apps").iloc[::-1]
axes[0].barh(top["genre"], top["apps"] / 1000, color="#34d399")
axes[0].set_title("Largest genres (apps, 000s)")
axes[0].set_xlabel("Apps with 1K+ installs (thousands)")

win = df.nlargest(8, "million_install_rate_pct").iloc[::-1]
axes[1].barh(win["genre"], win["million_install_rate_pct"], color="#f59e0b")
axes[1].set_title("Million-install hit rate by genre")
axes[1].set_xlabel("% of genre apps reaching 1M+ installs")

happy = df.nlargest(8, "median_rating").iloc[::-1]
axes[2].barh(happy["genre"], happy["median_rating"], color="#60a5fa")
axes[2].set_xlim(3.5, 4.7)
axes[2].set_title("Happiest users (median rating)")
axes[2].set_xlabel("Median stars")

for ax in axes:
    ax.tick_params(labelsize=9)
    ax.grid(axis="x", alpha=0.2)
fig.tight_layout()
fig.savefig("images/play-store-2026-dashboard.png", dpi=200, bbox_inches="tight")
print(df.sort_values("million_install_rate_pct", ascending=False)
        [["genre", "apps", "median_rating", "million_install_rate_pct"]]
        .round(2).to_string(index=False))
print("Saved images/play-store-2026-dashboard.png")

# --- Timeline 2018 -> 2027 (single source: 42matters) ---
tl = pd.read_csv("data/store_timeline_2018_2027.csv", parse_dates=["date"])
fig2, ax = plt.subplots(figsize=(12, 5))
ax.plot(tl["date"], tl["apps"] / 1e6, marker="o", color="#34d399", linewidth=2.5)
ax.fill_between(tl["date"], tl["apps"] / 1e6, alpha=0.15, color="#34d399")
for _, r in tl.iterrows():
    ax.annotate(f"{r['apps']/1e6:.2f}M", (r["date"], r["apps"]/1e6),
                textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8)
ax.set_title("Google Play apps listed, 2018 → 2027 (42matters)", fontsize=14, fontweight="bold")
ax.set_ylabel("Apps (millions)")
ax.grid(alpha=0.2)
fig2.tight_layout()
fig2.savefig("images/play-store-timeline-2018-2027.png", dpi=200, bbox_inches="tight")
print("Saved images/play-store-timeline-2018-2027.png")
