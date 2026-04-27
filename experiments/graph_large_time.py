import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/large_tests_summary.csv")
labels = [f"({m}, {n}, {p:.2f})" for m, n, p in zip(df["m_size"], df["n_sets"], df["p"])]

x = np.arange(len(labels))

greedy = df["greedy_avg_time"]
smallest = df["smallest_avg_time"]
largest = df["largest_avg_time"]
lp = df["lp_avg_time"]

plt.figure(figsize=(12, 6))

plt.plot(x, greedy, marker="o", label="greedy", color="C0")
plt.plot(x, smallest, marker="o", label="smallest", color="C1")
plt.plot(x, largest, marker="o", label="largest", color="C2")
plt.plot(x, lp, marker="o", label="LP", color="C3")

plt.xticks(x, labels)
plt.xlabel("Наборы (|M|, n, p)")
plt.ylabel("Среднее время, с")
plt.title("Large tests: время")
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_large_time.png", dpi=200)
plt.show()
