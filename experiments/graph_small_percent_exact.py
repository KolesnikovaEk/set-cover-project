import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/small_tests_summary.csv")


labels = [f"({m}, {n}, {p:.2f})" for m, n, p in zip(df["m_size"], df["n_sets"], df["p"])]

greedy = 100 * df["greedy_equal_exact"] / df["count_tests"]
smallest = 100 * df["smallest_equal_exact"] / df["count_tests"]
largest = 100 * df["largest_equal_exact"] / df["count_tests"]
lp = 100 * df["lp_equal_exact"] / df["count_tests"]

x = np.arange(len(labels))
width = 0.2

plt.figure(figsize=(12, 6))

plt.bar(x - 1.5 * width, greedy, width, label="greedy")
plt.bar(x - 0.5 * width, smallest, width, label="smallest")
plt.bar(x + 0.5 * width, largest, width, label="largest")
plt.bar(x + 1.5 * width, lp, width, label="LP")

plt.xticks(x, labels)
plt.xlabel("Наборы (|M|, n, p)")
plt.ylabel("Процент совпадений с exact")
plt.title("Small tests: % exact")
plt.ylim(0, 105)
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_small_exact.png", dpi=200)
plt.show()
