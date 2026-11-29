from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "local_environmental_samples.csv")
print("Record count:", len(df))
print("Unique sample IDs:", df["Sample_ID"].nunique())
print("Sample types:\n", df["Sample_Type"].value_counts())
print("\nDescriptive statistics (environmental samples only):")
print(df[["pH","BOD_mg_L","COD_mg_L","TDS_mg_L","Turbidity_NTU","Conductivity_uS_cm"]].describe().round(2))
print("\nMissing values:")
print(df.isna().sum())
print("\nImportant: records are drains/lake inlet, not factory effluent.")
