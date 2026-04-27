import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/bounded_frequency_summary.csv")

labels = [ f"({m}, {n}, {f})" for m, n, f in zip(df["m_size"], df["n_sets"], df["input_f"])]

greedy = 100 * (df["greedy_avg_ratio"] - 1)
smallest = 100 * (df["smallest_avg_ratio"] - 1)
largest = 100 * (df["largest_avg_ratio"] - 1)
lp = 100 * (df["lp_avg_ratio"] - 1)

x = np.arange(len(labels))
width = 0.2

plt.figure(figsize=(12, 6))

plt.bar(x - 1.5 * width, greedy, width, label="greedy")
plt.bar(x - 0.5 * width, smallest, width, label="smallest")
plt.bar(x + 0.5 * width, largest, width, label="largest")
plt.bar(x + 1.5 * width, lp, width, label="LP")

plt.xticks(x, labels)
plt.xlabel("Наборы (|M|, n, f)")
plt.ylabel("Среднее превышение над exact, %")
plt.title("Bounded frequency: avg excess over exaxct (%)")
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_bounded_avg_ratio.png", dpi=200)
plt.show()
