"""Consistency checks that need no generator (except 1 and 4's margins, which re-use replay.py's draws).

Reads Table_1.csv (the supplementary sheet, transcribed) and compares it with numbers quoted from the paper's
Tables 1-4. Paper numbers below are copied from the article's tables.
"""
import csv

import numpy as np
from scipy import stats

import replay

rows = list(csv.DictReader(open("Table_1.csv", newline="", encoding="utf-8")))
col = lambda c: np.array([float(r[c]) for r in rows])
txt = lambda c: np.array([r[c] for r in rows])
male = txt("Sex") == "Male"
pain = txt("Pain_Status") == "Yes"
N = len(rows)

print("1. Stream layout (replay.py): one RandomState(42); 12 consecutive blocks of 550 draws, in sheet order")
print("   ", " -> ".join(replay.ORDER))
rs = np.random.RandomState(42)
rs.normal(0, 1, N)
u_sex = rs.random_sample(N)
for _ in range(5):
    rs.normal(0, 1, N)
rs.normal(0, 1, N)  # Beighton
for _ in range(3):
    rs.normal(0, 1, N)
u_pain = rs.random_sample(N)
print(f"    Sex draws: Male iff u < {replay.P_MALE}; largest u among Male {u_sex[male].max():.4f}, "
      f"smallest u among Female {u_sex[~male].min():.4f}")
print(f"    Pain draws: Yes iff u < {replay.P_PAIN}; largest u among Yes {u_pain[pain].max():.4f}, "
      f"smallest u among No {u_pain[~pain].min():.4f}")

print("\n2. Table 1 'mean ± SD' versus the sheet (stated | sheet mean, sd | generator parameters)")
t1 = {"Age": (11.45, 2.01), "BMI": (19.82, 3.45), "School_Grade": (5.6, 1.3), "Screen_Time_hrs_day": (3.72, 1.48),
      "Physical_Activity_hrs_week": (4.93, 2.15), "Backpack_Load_pct": (12.23, 3.41), "Beighton_Score": (3.12, 2.35),
      "FPI_6": (5.34, 2.02), "Y_Balance_cm": (83.45, 10.87), "Lower_Limb_Strength_N": (142.68, 29.44)}
for c, (m, s) in t1.items():
    x = col(c)
    par = replay.BEIGHTON if c == "Beighton_Score" else replay.NORMALS[c][:2]
    print(f"    {c:28s} stated {m:7.2f} ± {s:5.2f} | sheet {x.mean():7.3f} ± {x.std(ddof=1):6.3f} | params {par[0]} , {par[1]}")
print("    The stated figures equal the parameters of the generator calls, not the sheet's own mean and SD.")

print("\n3. Sex (Table 1: 'Sex (Male) 278 (50.55%)')")
print(f"    sheet: {male.sum()} male ({100*male.mean():.2f}%), {(~male).sum()} female; 278/550 = {100*278/550:.2f}%")
print(f"    0.5055 is the threshold used by the generator: {replay.P_MALE}")

print("\n4. Pain (Table 2: '1-month prevalence ... 156 (28.36%)')")
print(f"    sheet: Pain_Status 'Yes' = {pain.sum()} ({100*pain.mean():.2f}%); 156/550 = {100*156/550:.2f}%")
print(f"    threshold used by the generator: {replay.P_PAIN}; draws below it: {(u_pain < replay.P_PAIN).sum()}")

print("\n5. Denominators implied by the paper's own percentages")
for lab, n, pct in [("pain 8-11 yrs", 62, 24.12), ("pain 12-15 yrs", 94, 33.81), ("pain males", 64, 23.02),
                    ("pain females", 92, 33.09)]:
    print(f"    {lab:16s} {n}/{pct}% -> denominator {n / (pct / 100):.1f}")
print("    males 278 + females 278 = 556 (Table 1: 550 children, 278 male); 257 + 278 = 535 in the two age bands")
age = col("Age")
print(f"    sheet: age range {age.min():.2f}-{age.max():.2f}; <8: {(age < 8).sum()}, 8-11.99: {((age >= 8) & (age < 12)).sum()}, "
      f"12-15.99: {((age >= 12) & (age < 16)).sum()}, >=16: {(age >= 16).sum()}")
print(f"    sheet: pain among males {pain[male].sum()}/{male.sum()}, among females {pain[~male].sum()}/{(~male).sum()}")

print("\n6. Table 4 (with pain vs without pain) recomputed from the sheet; Welch t-test")
t4 = [("Screen_Time_hrs_day", (4.26, 1.39), (3.47, 1.32), 0.012), ("Backpack_Load_pct", (13.54, 2.98), (11.54, 2.71), 0.018),
      ("Physical_Activity_hrs_week", (3.91, 1.75), (5.34, 2.01), 0.004), ("Beighton_Score", (4.23, 2.08), (2.98, 1.86), 0.001),
      ("FPI_6", (6.02, 1.83), (4.87, 1.71), 0.006), ("BMI", (21.11, 3.24), (19.03, 3.18), 0.023),
      ("Lower_Limb_Strength_N", (129.84, 26.45), (148.72, 28.56), 0.009), ("Y_Balance_cm", (79.65, 11.07), (85.93, 10.14), 0.015)]
print(f"    {'variable':28s} {'paper with / without':>26s} {'paper p':>8s} | {'sheet with / without':>26s} {'sheet p':>8s}")
for c, a, b, p in t4:
    x = col(c)
    t = stats.ttest_ind(x[pain], x[~pain], equal_var=False)
    print(f"    {c:28s} {a[0]:6.2f}±{a[1]:5.2f} / {b[0]:6.2f}±{b[1]:5.2f} {p:8.3f} | "
          f"{x[pain].mean():6.2f}±{x[pain].std(ddof=1):5.2f} / {x[~pain].mean():6.2f}±{x[~pain].std(ddof=1):5.2f} {t.pvalue:8.3f}")
sig = sum(stats.ttest_ind(col(c)[pain], col(c)[~pain], equal_var=False).pvalue < 0.05 for c, *_ in t4)
print(f"    variables with p < 0.05 in the sheet: {sig} of {len(t4)} (paper: 8 of 8)")
print("    Pain_Status is drawn from its own uniform stream, so it is independent of every other column.")
cors = ", ".join(f"{c.split('_')[0]} {np.corrcoef(col(c), pain)[0, 1]:+.3f}" for c, *_ in t4)
print("    point-biserial r with Pain_Status:", cors)

print("\n7. Rounding, ranges and bounds in the sheet")
for c in replay.ORDER:
    if c in ("Sex", "Pain_Status"):
        continue
    x = col(c)
    dec = max(len(r[c].split(".")[1]) if "." in r[c] else 0 for r in rows)
    print(f"    {c:28s} min {x.min():8.2f} max {x.max():8.2f} max decimals {dec}  negatives {(x < 0).sum()}")
b = col("Beighton_Score")
print(f"    Beighton_Score: integers 0-9 only: {bool(np.all(b == np.round(b)))}; at 0: {(b == 0).sum()}, at 9: {(b == 9).sum()}")
rs = np.random.RandomState(42)
rs.normal(0, 1, N); rs.random_sample(N)
for _ in range(5):
    rs.normal(0, 1, N)
x = replay.BEIGHTON[0] + replay.BEIGHTON[1] * rs.normal(0, 1, N)
print(f"    Beighton generator output before rounding and clipping: below -0.5: {(x < -0.5).sum()}, "
      f"above 9.5: {(x > 9.5).sum()} (these are set to 0 / 9)")
print("    The paper's Table 1 gives the score range as 0-9.")
