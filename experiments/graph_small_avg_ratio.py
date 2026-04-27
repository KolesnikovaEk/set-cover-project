import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/small_tests_summary.csv")

labels = [f"({m}, {n}, {p:.2f})" for m, n, p in zip(df["m_size"], df["n_sets"], df["p"])]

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
plt.xlabel("Наборы (|M|, n, p)")
plt.ylabel("Среднее превышение над exact (%)")
plt.title("Small tests: среднее превышение над exact (%)")
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_small_avg_ratio.png", dpi=200)
plt.show()
