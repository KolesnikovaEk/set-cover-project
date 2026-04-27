import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


df = pd.read_csv("data/bounded_frequency_vary_f_summary.csv")

labels = [f"({m}, {n}, {f})" for m, n, f in zip(df["m_size"], df["n_sets"], df["input_f"])]

greedy = 100 * df["greedy_equal_exact"] / df["count_tests"]
smallest = 100 * df["smallest_equal_exact"] / df["count_tests"]
largest = 100 * df["largest_equal_exact"] / df["count_tests"]
lp = 100 * df["lp_equal_exact"] / df["count_tests"]

x = np.arange(len(labels))
width = 0.2

plt.figure(figsize=(12, 6))

plt.bar(x - 1.5 * width, greedy, width, label="greedy", color="C0")
plt.bar(x - 0.5 * width, smallest, width, label="smallest", color="C1")
plt.bar(x + 0.5 * width, largest, width, label="largest", color="C2")
plt.bar(x + 1.5 * width, lp, width, label="LP", color="C3")

plt.xticks(x, labels, fontsize=6)
plt.xlabel("Наборы (|M|, n, f)")
plt.ylabel("Процент совпадений с exact")
plt.title("Bounded frequency: % exact")
plt.ylim(0, 105)
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("experiments/graphs/graph_bounded_percent_exact_vary_f.png", dpi=200)
plt.show()
