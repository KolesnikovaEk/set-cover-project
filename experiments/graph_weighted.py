import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/weighted_bounded_summary.csv")

labels = [f"({m}, {n}, {f})" for m, n, f in zip(df["m_size"], df["n_sets"], df["input_f"])]

usual_greedy = 100 * (df["unweighted_greedy_avg_ratio"] - 1)
weighted_greedy = 100 * (df["weighted_greedy_avg_ratio"] - 1)

x = np.arange(len(labels))

plt.figure(figsize=(12, 6))

plt.plot(x, usual_greedy, marker="o", label="greedy", color="C0")
plt.plot(x, weighted_greedy, marker="o", label="weighted greedy", color="C3")

plt.xticks(x, labels)
plt.xlabel("Наборы (|M|, n, f)")
plt.ylabel("Среднее превышение над exact, %")
plt.title("Взвешенный случай ограниченной частоты: среднее превышение над exact (%)")
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_weighted.png", dpi=200)
plt.show()
