import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

df = pd.read_csv("data/bounded_frequency_raw.csv")

groups = df[["m_size", "n_sets", "input_f"]].drop_duplicates().reset_index(drop=True)

labels = [f"({m}, {n}, {f})" for m, n, f in zip(groups["m_size"], groups["n_sets"], groups["input_f"])]

def collect_ratio(column_name):
    data = []
    for m, n, f in zip(groups["m_size"], groups["n_sets"], groups["input_f"]):
        values = df[(df["m_size"] == m) & (df["n_sets"] == n) & (df["input_f"] == f)][column_name].dropna().values
        data.append(values)
    return data

greedy_data = collect_ratio("greedy_ratio")
smallest_data = collect_ratio("smallest_ratio")
largest_data = collect_ratio("largest_ratio")
lp_data = collect_ratio("lp_ratio")

x = np.arange(len(labels))

offsets = [-0.27, -0.09, 0.09, 0.27]
width = 0.14

plt.figure(figsize=(13, 6))

def draw_boxplot(data, positions, color):
    bp = plt.boxplot(
        data,
        positions=positions,
        widths=width,
        patch_artist=True,
        manage_ticks=False,
        showfliers=True
    )
    for box in bp["boxes"]:
        box.set(facecolor=color, alpha=0.6)
    for whisker in bp["whiskers"]:
        whisker.set(color=color)
    for cap in bp["caps"]:
        cap.set(color=color)
    for median in bp["medians"]:
        median.set(color="black", linewidth=1.5)
    for flier in bp["fliers"]:
        flier.set(marker="o", markersize=4, markerfacecolor=color, markeredgecolor=color, alpha=0.6)
    return bp

draw_boxplot(greedy_data, x + offsets[0], "C0")
draw_boxplot(smallest_data, x + offsets[1], "C1")
draw_boxplot(largest_data, x + offsets[2], "C2")
draw_boxplot(lp_data, x + offsets[3], "C3")

plt.xticks(x, labels)
plt.xlabel("Наборы (|M|, n, f)")
plt.ylabel("Отношение размера решения к exact")
plt.title("Bounded frequency: отношение размера решения к exact")
plt.grid(axis="y", alpha=0.3)
plt.axhline(1.0, color="gray", linestyle="--", linewidth=1)

legend_handles = [
    Patch(facecolor="C0", edgecolor="C0", alpha=0.6, label="greedy"),
    Patch(facecolor="C1", edgecolor="C1", alpha=0.6, label="smallest"),
    Patch(facecolor="C2", edgecolor="C2", alpha=0.6, label="largest"),
    Patch(facecolor="C3", edgecolor="C3", alpha=0.6, label="LP"),
]

plt.legend(handles=legend_handles)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_bounded_boxplot.png", dpi=200)
plt.show()
