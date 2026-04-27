import pandas as pd
import matplotlib.pyplot as plt

summary = pd.read_csv("data/large_tests_summary.csv")

case_labels = [
    f"({m}, {n}, {p:.2f})"
    for m, n, p in zip(summary["m_size"], summary["n_sets"], summary["p"])
]

table = pd.DataFrame({
    "avg real f": summary["avg_f"],

    "greedy size": summary["greedy_avg_size"],
    "smallest size": summary["smallest_avg_size"],
    "largest size": summary["largest_avg_size"],
    "LP size": summary["lp_avg_size"],

    "greedy time": summary["greedy_avg_time"],
    "smallest time": summary["smallest_avg_time"],
    "largest time": summary["largest_avg_time"],
    "LP time": summary["lp_avg_time"],
})

table = table.round({
    "avg real f": 2,
    "greedy size": 2,
    "smallest size": 2,
    "largest size": 2,
    "LP size": 2,
    "greedy time": 6,
    "smallest time": 6,
    "largest time": 6,
    "LP time": 6,
})

table.index = case_labels
table = table.T

table = table.astype(object)
time_rows = ["greedy time", "smallest time", "largest time", "LP time"]
for row in time_rows:
    table.loc[row] = table.loc[row].map(lambda x: f"{float(x):.6f}".rstrip("0").rstrip("."))

print(table)

fig, ax = plt.subplots(figsize=(14, 5.5))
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
plt.savefig("experiments/tables/large_tests_table.png", dpi=300, bbox_inches="tight")
plt.show()
