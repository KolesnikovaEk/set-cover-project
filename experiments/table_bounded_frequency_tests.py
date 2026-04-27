import pandas as pd
import matplotlib.pyplot as plt

summary = pd.read_csv("data/bounded_frequency_summary.csv")

case_labels = [
    f"({m}, {n}, {f})"
    for m, n, f in zip(summary["m_size"], summary["n_sets"], summary["input_f"])
]

table = pd.DataFrame({
    "avg real f": summary["avg_real_f"],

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

    "greedy time": summary["greedy_avg_time"],
    "smallest time": summary["smallest_avg_time"],
    "largest time": summary["largest_avg_time"],
    "LP time": summary["lp_avg_time"],
    "exact time": summary["exact_avg_time"],
})

# округление
table = table.round({
    "avg real f": 2,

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

    "greedy time": 6,
    "smallest time": 6,
    "largest time": 6,
    "LP time": 6,
    "exact time": 6,
})

table.index = case_labels
table = table.T

table = table.astype(object)
time_rows = ["greedy time", "smallest time", "largest time", "LP time", "exact time"]
for row in time_rows:
    table.loc[row] = table.loc[row].map(lambda x: f"{x:.6f}")

fig, ax = plt.subplots(figsize=(14, 8))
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
tbl.scale(0.7, 1.6)


for col in range(len(table.columns)):
    for row in range(len(table.index) + 1):
        tbl[(row, col)].set_width(0.13)
for (row, col), cell in tbl.get_celld().items():
    if row == 0 or col == -1:
        cell.set_text_props(weight="bold")

plt.tight_layout()
plt.savefig("experiments/tables/bounded_frequency_table.png", dpi=300, bbox_inches="tight")
plt.show()
