# scripts/build_integrated.py
# 🩺 Healthcare Big Data Integration Prototype
# Merges EHR, Wearable, and Genomics data into one clean dataset

import pandas as pd
from pathlib import Path

# Define paths
root = Path(__file__).resolve().parents[1]  # go one folder up from /scripts
data_path = root / "data"

# Load the three datasets
ehr = pd.read_csv(data_path / "ehr_sample.csv")
wear = pd.read_csv(data_path / "wearable_sample.csv")
geno = pd.read_csv(data_path / "genomics_sample.csv")

# Summaries per patient
ehr_summary = ehr.groupby("patient_id").agg({
    "age": "first",
    "sex": "first",
    "diagnosis": lambda x: x.mode()[0] if not x.mode().empty else "Unknown"
}).reset_index()

wear_summary = wear.groupby("patient_id").agg({
    "heart_rate": "mean",
    "steps": "mean",
    "sleep_hours": "mean"
}).reset_index()

geno_summary = geno.groupby("patient_id").agg({
    "risk_score": "mean"
}).reset_index()

# Merge all summaries
patient_df = ehr_summary.merge(wear_summary, on="patient_id", how="left").merge(geno_summary, on="patient_id", how="left")

# Add a combined health index
patient_df["overall_health_index"] = (
    (patient_df["heart_rate"].fillna(0) / patient_df["heart_rate"].max()) * 0.3 +
    (patient_df["steps"].fillna(0) / patient_df["steps"].max()) * 0.3 +
    ((1 - patient_df["risk_score"].fillna(0)) * 0.4)
)

# Save the integrated dataset
output_file = data_path / "patient_integrated.csv"
patient_df.to_csv(output_file, index=False)

print(f"✅ Integrated dataset created successfully: {output_file}")
print(patient_df.head())
