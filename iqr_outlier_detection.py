"""
Post 3 — IQR & Outlier Detection
Series: Introduction to Statistics with Python (DataCamp)
Author: Mateo Murcia | github.com/mateomur/iqr-outlier-detection
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import font_manager

# ── Fonts ────────────────────────────────────────────────────────────────────
for f in ["fonts/Montserrat-Bold.ttf",
          "fonts/Montserrat-Regular.ttf",
          "fonts/Montserrat-Italic.ttf"]:
    font_manager.fontManager.addfont(f)

BOLD   = font_manager.FontProperties(fname="fonts/Montserrat-Bold.ttf")
REG    = font_manager.FontProperties(fname="fonts/Montserrat-Regular.ttf")
ITALIC = font_manager.FontProperties(fname="fonts/Montserrat-Italic.ttf")

plt.rcParams["font.family"] = "Montserrat"

# ── Palette ───────────────────────────────────────────────────────────────────
RED   = "#e63946"
CREAM = "#f1faee"
TEAL  = "#a8dadc"
BLUE  = "#457b9d"
NAVY  = "#1d3557"
BG    = "#ffffff"
MUTED = "#6b7f8a"

# ── Data ──────────────────────────────────────────────────────────────────────
np.random.seed(42)
core = np.random.normal(loc=50, scale=8, size=80)
outliers = np.array([2, 5, 95, 102, 110])
data = np.concatenate([core, outliers])

# ── Stats ─────────────────────────────────────────────────────────────────────
Q1  = np.percentile(data, 25)
Q3  = np.percentile(data, 75)
IQR = Q3 - Q1
lower_fence = Q1 - 1.5 * IQR
upper_fence = Q3 + 1.5 * IQR
mean = np.mean(data)
std  = np.std(data)

flagged = data[(data < lower_fence) | (data > upper_fence)]
clean   = data[(data >= lower_fence) & (data <= upper_fence)]

# ── Figure ────────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(14, 8), facecolor=BG)

# Title block
fig.text(0.5, 0.96,
         "IQR vs Standard Deviation for Outlier Detection",
         ha="center", va="top", fontsize=20, color=NAVY,
         fontproperties=BOLD)
fig.text(0.5, 0.905,
         "Same dataset. Two approaches. One of them is fooled by extremes.",
         ha="center", va="top", fontsize=12, color=MUTED,
         fontproperties=ITALIC)

# ── LEFT PANEL — Std Dev approach ────────────────────────────────────────────
ax1 = fig.add_axes([0.05, 0.12, 0.42, 0.72])
ax1.set_facecolor(CREAM)

# Strip plot (jittered dots)
np.random.seed(7)
jitter = np.random.uniform(-0.15, 0.15, size=len(data))
colors_left = [RED if (x < mean - 2*std or x > mean + 2*std) else BLUE
               for x in data]
ax1.scatter(data, jitter, c=colors_left, s=40, alpha=0.85, zorder=3)

# Mean ± 2 std shaded zone
ax1.axvspan(mean - 2*std, mean + 2*std, alpha=0.12, color=BLUE, zorder=1)
ax1.axvline(mean, color=NAVY, lw=2, ls="-", zorder=4, label=f"Mean = {mean:.1f}")
ax1.axvline(mean - 2*std, color=MUTED, lw=1.5, ls="--", zorder=4)
ax1.axvline(mean + 2*std, color=MUTED, lw=1.5, ls="--", zorder=4)

# Annotations
ax1.text(mean, 0.35, f"mean = {mean:.1f}", ha="center", fontsize=9,
         color=NAVY, fontproperties=BOLD)
ax1.text(mean - 2*std, 0.35, f"mean-2sd\n{mean-2*std:.1f}", ha="center",
         fontsize=8, color=MUTED, fontproperties=REG)
ax1.text(mean + 2*std, 0.35, f"mean+2sd\n{mean+2*std:.1f}", ha="center",
         fontsize=8, color=MUTED, fontproperties=REG)

n_std_flagged = sum(1 for x in data if x < mean - 2*std or x > mean + 2*std)
ax1.text(0.5, -0.42,
         f"sd = {std:.1f}   ->   {n_std_flagged} outliers flagged",
         ha="center", transform=ax1.transAxes,
         fontsize=10, color=RED, fontproperties=BOLD)
ax1.text(0.5, -0.52,
         "Outliers inflate sd -> fences move outward -> misses extremes",
         ha="center", transform=ax1.transAxes,
         fontsize=8.5, color=MUTED, fontproperties=ITALIC)

ax1.set_title("Standard Deviation  (mean +/- 2sd)", fontsize=13, color=NAVY,
              pad=10, fontproperties=BOLD)
ax1.set_xlim(-10, 125)
ax1.set_ylim(-0.6, 0.6)
ax1.set_yticks([])
ax1.spines[["top", "right", "left"]].set_visible(False)
ax1.spines["bottom"].set_color(NAVY)
ax1.tick_params(colors=NAVY, labelsize=9)

# ── RIGHT PANEL — IQR approach ───────────────────────────────────────────────
ax2 = fig.add_axes([0.54, 0.12, 0.42, 0.72])
ax2.set_facecolor(CREAM)

colors_right = [RED if (x < lower_fence or x > upper_fence) else TEAL
                for x in data]
ax2.scatter(data, jitter, c=colors_right, s=40, alpha=0.85, zorder=3)

# IQR box
ax2.axvspan(Q1, Q3, alpha=0.25, color=TEAL, zorder=1)
# Fences
ax2.axvline(lower_fence, color=RED, lw=2, ls="--", zorder=4)
ax2.axvline(upper_fence, color=RED, lw=2, ls="--", zorder=4)
ax2.axvline(Q1, color=BLUE, lw=1.5, ls="-", zorder=4)
ax2.axvline(Q3, color=BLUE, lw=1.5, ls="-", zorder=4)

# Annotations
ax2.text(Q1, 0.38, f"Q1\n{Q1:.1f}", ha="center", fontsize=8,
         color=BLUE, fontproperties=BOLD)
ax2.text(Q3, 0.38, f"Q3\n{Q3:.1f}", ha="center", fontsize=8,
         color=BLUE, fontproperties=BOLD)
ax2.text(lower_fence, 0.38, f"Lower\nFence\n{lower_fence:.1f}",
         ha="center", fontsize=8, color=RED, fontproperties=BOLD)
ax2.text(upper_fence, 0.38, f"Upper\nFence\n{upper_fence:.1f}",
         ha="center", fontsize=8, color=RED, fontproperties=BOLD)
ax2.text((Q1+Q3)/2, -0.28, f"IQR = {IQR:.1f}",
         ha="center", fontsize=9, color=NAVY, fontproperties=BOLD)

ax2.text(0.5, -0.42,
         f"IQR = {IQR:.1f}   →   {len(flagged)} outliers flagged",
         ha="center", transform=ax2.transAxes,
         fontsize=10, color=RED, fontproperties=BOLD)
ax2.text(0.5, -0.52,
         "Fences use middle 50% — robust to extremes by design",
         ha="center", transform=ax2.transAxes,
         fontsize=8.5, color=MUTED, fontproperties=ITALIC)

ax2.set_title("Interquartile Range  (Q1/Q3 ± 1.5×IQR)", fontsize=13,
              color=NAVY, pad=10, fontproperties=BOLD)
ax2.set_xlim(-10, 125)
ax2.set_ylim(-0.6, 0.6)
ax2.set_yticks([])
ax2.spines[["top", "right", "left"]].set_visible(False)
ax2.spines["bottom"].set_color(NAVY)
ax2.tick_params(colors=NAVY, labelsize=9)

# ── Formula bar at bottom ─────────────────────────────────────────────────────
fig.text(0.5, 0.035,
         "IQR = Q3 − Q1     |     Lower fence = Q1 − 1.5×IQR     |     Upper fence = Q3 + 1.5×IQR",
         ha="center", fontsize=10, color=NAVY, fontproperties=BOLD)

# ── Divider line ──────────────────────────────────────────────────────────────
fig.add_artist(plt.Line2D([0.5, 0.5], [0.10, 0.90],
               transform=fig.transFigure,
               color=NAVY, lw=1, alpha=0.2))

# ── Watermark ─────────────────────────────────────────────────────────────────
fig.text(0.99, 0.01, "Mateo Murcia | github.com/mateomur/iqr-outlier-detection",
         ha="right", fontsize=7.5, color=MUTED, fontproperties=ITALIC)

plt.savefig("iqr_outlier_detection.png", dpi=180, bbox_inches="tight",
            facecolor=BG)
print("Saved: iqr_outlier_detection.png")
