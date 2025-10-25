🩺 Healthcare Big Data Integration – Analytics Prototype
📌 Overview

Hospitals often struggle to provide personalized care due to fragmented patient data across systems.
This project demonstrates a prototype for integrating Electronic Health Records (EHR), Wearable IoT data, and Genomic information into one analytical dataset to derive actionable patient insights.

Goal: Build a simplified healthcare analytics pipeline that merges heterogeneous health data sources and visualizes patient health and risk patterns in Power BI.

⚙️ Tech Stack

Python (Pandas) – Data cleaning, integration, feature engineering

Power BI – Data visualization and dashboard creation

Tools/Concepts: CSV ingestion, groupby aggregation, data normalization, KPI visualization

🧩 Data Integration Workflow

Input Datasets

ehr_sample.csv – Patient demographic & diagnosis data

wearable_sample.csv – Heart rate, steps, and sleep stats from wearables

genomics_sample.csv – Simplified genetic risk scores

Integration Script
File: scripts/build_integrated.py

Aggregates and merges EHR, wearable, and genomics data by patient_id

Computes an overall_health_index using normalized features

Outputs final merged dataset:

data/patient_integrated.csv


Data Visualization (Power BI)
File: powerbi/patient_insights.pbix

Bar Chart: Diagnosis Distribution

Column Chart: Average Health Index by Diagnosis

Scatter Plot: Steps vs Heart Rate

KPI Card: Average Risk Score

📊 Example Insights

Identify patient clusters with high risk and low activity levels.

Observe trends between physical activity and cardiovascular indicators.

Provide clinicians with quick, data-driven insights for patient prioritization.

🧠 Learning Outcome

Applied data wrangling and integration using Python Pandas.

Created interactive healthcare analytics dashboards with Power BI.

Demonstrated end-to-end workflow from raw data to visualization.

📁 Project Structure
Healthcare-Analytics/
│
├── data/
│   ├── ehr_sample.csv
│   ├── wearable_sample.csv
│   ├── genomics_sample.csv
│   ├── patient_integrated.csv
│
├── scripts/
│   ├── build_integrated.py
│
├── powerbi/
│   ├── patient_insights.pbix
│
└── README.md

🧾 Author

Ruthik Siva Manikanta Bodicherla
Data Science & ML Enthusiast | Healthcare Analytics Learner