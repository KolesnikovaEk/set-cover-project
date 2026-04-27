import pandas as pd
import matplotlib.pyplot as plt

summary = pd.read_csv("data/small_tests_summary.csv")

case_labels = [
    f"({m}, {n}, {p:.2f})"
    for m, n, p in zip(summary["m_size"], summary["n_sets"], summary["p"])
]

table = pd.DataFrame({
    "greedy % exact": 100 * summary["greedy_equal_exact"] / summary["count_tests"],
    "smallest % exact": 100 * summary["smallest_equal_exact"] / summary["count_tests"],
    "largest % exact": 100 * summary["largest_equal_exact"] / summary["count_tests"],
    "LP % exact": 100 * summary["lp_equal_exact"] / summary["count_tests"],

    "greedy avg": summary["greedy_avg_ratio"],
    "smallest avg": summary["smallest_avg_ratio"],
    "largest avg": summary["largest_avg_ratio"],
    "LP avg": summary["lp_avg_ratio"],

    "greedy max": summary["greedy_max_ratio"],
    "smallest max": summary["smallest_max_ratio"],
    "largest max": summary["largest_max_ratio"],
    "LP max": summary["lp_max_ratio"],
})

table = table.round({
    "greedy % exact": 1,
    "smallest % exact": 1,
    "largest % exact": 1,
    "LP % exact": 1,
    "greedy avg": 3,
    "smallest avg": 3,
    "largest avg": 3,
    "LP avg": 3,
    "greedy max": 3,
    "smallest max": 3,
    "largest max": 3,
    "LP max": 3,
})

table.index = case_labels
table = table.T

fig, ax = plt.subplots(figsize=(13, 6))
ax.axis("off")

tbl = ax.table(
    cellText=table.values,
    rowLabels=table.index,
    colLabels=table.columns,
    cellLoc="center",
    rowLoc="center",
    loc="center"
)

tbl.auto_set_font_size(False)
tbl.set_fontsize(10)
tbl.scale(0.5, 1.6)

for col in range(len(table.columns)):
    for row in range(len(table.index) + 1):
        tbl[(row, col)].set_width(0.13)
for (row, col), cell in tbl.get_celld().items():
    if row == 0 or col == -1:
        cell.set_text_props(weight="bold")

plt.tight_layout()
plt.savefig("experiments/tables/small_tests_table.png", dpi=300, bbox_inches="tight")
plt.show()
