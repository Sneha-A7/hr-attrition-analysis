from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "hr_raw.csv")
df["Left"] = (df["Attrition"] == "Yes").astype(int)

print("Rows:", len(df), "| Columns:", df.shape[1])
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
print("Overall attrition: {:.1%}".format(df["Left"].mean()))

df["IncomeBand"] = pd.cut(df["MonthlyIncome"], bins=[0, 3000, 6000, 10000, 100000],
                          labels=["Under 3K", "3K-6K", "6K-10K", "10K+"])

def rate(col):
    return (df.groupby(col, observed=True)
              .agg(employees=("Left", "size"), leavers=("Left", "sum"), attrition_rate=("Left", "mean"))
              .sort_values("attrition_rate", ascending=False))

for col in ["Department", "JobRole", "OverTime", "MaritalStatus", "IncomeBand"]:
    print(f"\n== {col} ==")
    print(rate(col).round(3))

out = ROOT / "outputs"
out.mkdir(exist_ok=True)

role = rate("JobRole")["attrition_rate"].sort_values()
role.plot(kind="barh", figsize=(9, 6), color="#c0392b")
plt.title("Attrition rate by job role")
plt.xlabel("Attrition rate")
plt.tight_layout()
plt.savefig(out / "attrition_by_role.png", dpi=150)
plt.close()

income = rate("IncomeBand")["attrition_rate"].reindex(["Under 3K", "3K-6K", "6K-10K", "10K+"])
income.plot(kind="bar", figsize=(8, 5), color="#2c7fb8", rot=0)
plt.title("Attrition rate by monthly income")
plt.ylabel("Attrition rate")
plt.tight_layout()
plt.savefig(out / "attrition_by_income.png", dpi=150)
plt.close()

print("\nSaved charts to outputs/")