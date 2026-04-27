import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/large_tests_summary.csv")

labels = [f"({m}, {n}, {p:.2f})" for m, n, p in zip(df["m_size"], df["n_sets"], df["p"])]

greedy = df["greedy_avg_size"]
smallest = df["smallest_avg_size"]
largest = df["largest_avg_size"]
lp = df["lp_avg_size"]

x = np.arange(len(labels))
width = 0.2

plt.figure(figsize=(12, 6))

plt.bar(x - 1.5 * width, greedy, width, label="greedy", color="C0")
plt.bar(x - 0.5 * width, smallest, width, label="smallest", color="C1")
plt.bar(x + 0.5 * width, largest, width, label="largest", color="C2")
plt.bar(x + 1.5 * width, lp, width, label="LP", color="C3")

plt.xticks(x, labels, rotation=15)
plt.xlabel("Наборы (|M|, n, p)")
plt.ylabel("Средний размер покрытия")
plt.title("Large tests: средний размер покрытия")
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_large_size.png", dpi=200)
plt.show()
