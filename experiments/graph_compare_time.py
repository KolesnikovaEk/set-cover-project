import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/compare_time_summary.csv")
df = df.sort_values("n_sets")

x = df["n_sets"]

greedy = df["greedy_median_time"]
lp = df["lp_median_time"]
exact = df["exact_median_time"]

plt.figure(figsize=(12, 6))

plt.plot(x, greedy, marker="o", label="greedy", color="C0")
plt.plot(x, lp, marker="o", label="LP", color="C3")
plt.plot(x, exact, marker="o", label="exact", color="C4")

plt.xlabel("n_sets")
plt.ylabel("Медианное время, с")
plt.title("Время работы greedy, LP и exact в зависимости от n")
plt.yscale("log")
plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()
plt.savefig("experiments/graphs/graph_compare_time.png", dpi=200)
plt.show()
