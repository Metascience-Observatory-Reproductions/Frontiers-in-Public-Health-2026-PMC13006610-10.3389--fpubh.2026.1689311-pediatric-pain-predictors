"""Regenerate Table_1.xlsx [Sheet1] of the supplementary file from one seeded NumPy stream.

One program, seeded once with 42, draws the 12 columns in sheet order, 550 draws per column:

    rs = np.random.RandomState(42)
    Age ... : rs.normal(mean, sd, 550)          Sex          : rs.random_sample(550) < 0.5055 -> Male
    Beighton: round(rs.normal(3.12, 2.35, 550)) clipped to 0..9
    Pain    : rs.random_sample(550) < 0.2836 -> Yes

Uses NumPy only. Writes compare.csv; exits non-zero if any cell differs from the published one.
"""
import csv
import sys

import numpy as np

N = 550
# (column, mean, sd, decimals) in sheet order; Sex, Beighton and Pain_Status are handled separately.
SEED = 42
P_MALE = 0.5055
P_PAIN = 0.2836
BEIGHTON = (3.12, 2.35)
NORMALS = {
    "Age": (11.45, 2.01, 2),
    "BMI": (19.82, 3.45, 2),
    "School_Grade": (5.6, 1.3, 1),
    "Screen_Time_hrs_day": (3.72, 1.48, 2),
    "Physical_Activity_hrs_week": (4.93, 2.15, 2),
    "Backpack_Load_pct": (12.23, 3.41, 2),
    "FPI_6": (5.34, 2.02, 2),
    "Y_Balance_cm": (83.45, 10.87, 2),
    "Lower_Limb_Strength_N": (142.68, 29.44, 2),
}
ORDER = ["Age", "Sex", "BMI", "School_Grade", "Screen_Time_hrs_day", "Physical_Activity_hrs_week",
         "Backpack_Load_pct", "Beighton_Score", "FPI_6", "Y_Balance_cm", "Lower_Limb_Strength_N",
         "Pain_Status"]


def generate():
    rs = np.random.RandomState(SEED)
    gen = {}
    for col in ORDER:
        if col == "Sex":
            u = rs.random_sample(N)
            gen[col] = np.where(u < P_MALE, "Male", "Female")
        elif col == "Pain_Status":
            u = rs.random_sample(N)
            gen[col] = np.where(u < P_PAIN, "Yes", "No")
        elif col == "Beighton_Score":
            x = rs.normal(BEIGHTON[0], BEIGHTON[1], N)
            gen[col] = np.clip(np.round(x), 0, 9)          # unrounded: x, kept in gen_raw
        else:
            m, s, _ = NORMALS[col]
            gen[col] = rs.normal(m, s, N)
    return gen


def main():
    with open("Table_1.csv", newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == N
    gen = generate()
    header = ["row"]
    for col in ORDER:
        header += [f"{col}_published", f"{col}_generated", f"{col}_diff"]
    out_rows = [[r["row"]] for r in rows]
    per_col = {}
    for col in ORDER:
        bad = 0
        for i, r in enumerate(rows):
            g = gen[col][i]
            p = r[col]
            if col in ("Sex", "Pain_Status"):
                ok = p == g
                out_rows[i] += [p, g, ""]
            elif col == "Beighton_Score":
                ok = int(p) == int(g)
                out_rows[i] += [p, repr(float(g)), "0" if ok else f"{float(p) - g:.2e}"]
            else:
                dec = NORMALS[col][2]
                pv = float(p)
                ok = round(float(g), dec) == pv
                d = pv - float(g)
                out_rows[i] += [p, repr(float(g)), f"{d:.2e}"]
            bad += 0 if ok else 1
        per_col[col] = N - bad
    with open("compare.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(out_rows)
    total = 0
    for col in ORDER:
        print(f"{col}: {per_col[col]} of {N} reproduced")
        total += per_col[col]
    n_all = N * len(ORDER)
    print(f"{total} of {n_all} cells reproduced at the printed precision.")
    sys.exit(0 if total == n_all else 1)


if __name__ == "__main__":
    main()
