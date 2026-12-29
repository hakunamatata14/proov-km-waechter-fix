# analyze.py
# SUMMARY (the numbers are computed below from fleet_history.csv; run this file to see them):
#   km_since_service is the strongest breakdown indicator, then avg_daily_km and load_factor.
#   odometer_km (total mileage) and age_years do NOT separate the two groups, so they are ignored.
#
# How it works: for every column we compare the cars that broke down with the ones that did not.
# "Effect size" (Cohen's d) = difference of the two group averages, measured in standard deviations.
# Rule of thumb used here: |d| >= 0.5 is a useful indicator, below that it is not.
# Limits: only 120 cars, and this shows a link, not a cause.

import pandas as pd

CSV_FILE = "fleet_history.csv"
TARGET = "broke_down"
COLUMNS = ["odometer_km", "age_years", "km_since_service", "avg_daily_km", "load_factor"]
USEFUL_EFFECT = 0.5


def effect_size(broke: pd.Series, ok: pd.Series) -> float:
    """Return Cohen's d: how far apart the two group averages are, in standard deviations."""
    n1, n2 = len(broke), len(ok)
    pooled_var = ((n1 - 1) * broke.var() + (n2 - 1) * ok.var()) / (n1 + n2 - 2)
    return (broke.mean() - ok.mean()) / pooled_var ** 0.5


def compare_groups(df: pd.DataFrame) -> pd.DataFrame:
    """Compare broke-down and not-broke-down cars, one row per column."""
    broke = df[df[TARGET] == 1]
    ok = df[df[TARGET] == 0]
    rows = []
    for col in COLUMNS:
        d = effect_size(broke[col], ok[col])
        rows.append({
            "column": col,
            "mean_broke_down": broke[col].mean(),
            "mean_ok": ok[col].mean(),
            "effect_size": d,
            "useful": abs(d) >= USEFUL_EFFECT,
        })
    return pd.DataFrame(rows)


def add_risk_score(df: pd.DataFrame, useful: pd.DataFrame) -> pd.DataFrame:
    """Add a 0-100 risk score: a weighted average of each useful column's rank among all cars.

    Each column's weight is its effect size. A column where LOWER values mean more risk
    (negative effect size) is flipped, so a high score always means high risk.
    """
    score = pd.Series(0.0, index=df.index)
    total_weight = 0.0
    for _, row in useful.iterrows():
        rank = df[row["column"]].rank(pct=True)          # 0..1, where this car sits in the fleet
        if row["effect_size"] < 0:
            rank = 1 - rank
        weight = abs(row["effect_size"])
        score = score + rank * weight
        total_weight = total_weight + weight
    out = df.copy()
    out["risk_score"] = (score / total_weight * 100).round(1)
    return out


def main() -> None:
    """Load the history, compare the groups, print the findings and the ranked cars."""
    df = pd.read_csv(CSV_FILE)
    n_broke = int((df[TARGET] == 1).sum())
    print(f"{len(df)} cars: {n_broke} broke down, {len(df) - n_broke} did not.\n")

    impossible = int((df["km_since_service"] > df["odometer_km"]).sum())
    if impossible:
        print(f"Data warning: {impossible} cars have km_since_service larger than odometer_km.\n")

    table = compare_groups(df)
    print("Group comparison (effect size = difference in standard deviations):")
    print(table.round(2).to_string(index=False))

    useful = table[table["useful"]]
    print("\nUseful indicators:", ", ".join(useful["column"]) or "none")
    print("Not useful:       ", ", ".join(table[~table["useful"]]["column"]) or "none")

    ranked = add_risk_score(df, useful).sort_values("risk_score", ascending=False)
    print("\nCars ranked by breakdown risk (highest first):")
    shown = ["car_id", "risk_score", "km_since_service", "avg_daily_km", "load_factor", TARGET]
    print(ranked[shown].to_string(index=False))


if __name__ == "__main__":
    main()
