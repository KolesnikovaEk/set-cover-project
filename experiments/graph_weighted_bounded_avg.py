import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/weighted_bounded_summary.csv")

labels = [f"({m}, {n}, {f})" for m, n, f in zip(df["m_size"], df["n_sets"], df["input_f"])]

unweighted = 100 * (df["unweighted_greedy_avg_ratio"] - 1)
weighted = 100 * (df["weighted_greedy_avg_ratio"] - 1)

x = np.arange(len(labels))
width = 0.3

plt.figure(figsize=(12, 6))

plt.bar(x - width/2, unweighted, width, label="usual greedy", color="C0")
plt.bar(x + width/2, weighted, width, label="weighted greedy", color="C3")

plt.xticks(x, labels)
plt.xlabel("Наборы (|M|, n, f)")
plt.ylabel("Среднее превышение над exact, %")
plt.title("Weighted bounded: среднее превышение над exact (%)")
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_weighted_bounded_avg.png", dpi=200)
plt.show()
