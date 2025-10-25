# 🩺 Healthcare Big Data Integration – Analytics Prototype  

> **Goal:** Integrate EHR, wearable IoT, and genomic data to build personalized healthcare insights through Python and Power BI.  

---

## 🌐 Overview  
Hospitals often struggle to provide personalized care due to fragmented patient data across multiple systems.  
This project demonstrates a **prototype architecture** that unifies **Electronic Health Records (EHR)**, **Wearable IoT streams**, and **Genomic data** into a single analytical dataset for improved diagnosis and patient outcomes.  

**Objective:** Build a simplified healthcare analytics pipeline that merges heterogeneous health data sources and visualizes patient health and risk patterns in Power BI.

---

## ⚙️ Tech Stack  

| Tool / Concept | Purpose |
|----------------|----------|
| **Python (Pandas)** | Data cleaning, integration, and transformation |
| **Power BI** | Visualization and dashboard creation |
| **Data Concepts** | CSV ingestion, groupby aggregation, normalization, KPI visualization |

---

## 🧩 Data Integration Workflow  

### 📂 Input Datasets  
| File | Description |
|------|--------------|
| `ehr_sample.csv` | Patient demographics & diagnosis data |
| `wearable_sample.csv` | Heart rate, steps, and sleep stats from wearables |
| `genomics_sample.csv` | Simplified genetic risk scores |

---

### 🧠 Integration Script  
📄 **File:** `scripts/build_integrated.py`  

🔹 Merges EHR, wearable, and genomics data by `patient_id`  
🔹 Computes an **overall_health_index** using normalized features  
🔹 Exports the integrated dataset as:  


---

## 📊 Power BI Visualization  

📁 **File:** `powerbi/patient_insights.pbix`  

| Visualization | Description |
|----------------|--------------|
| 📊 **Bar Chart** | Diagnosis Distribution |
| 📈 **Column Chart** | Avg. Health Index by Diagnosis |
| ⚙️ **Scatter Plot** | Steps vs Heart Rate |
| 💡 **KPI Card** | Average Risk Score |

---

## 🧠 Example Insights  

- 🔍 Identify patient clusters with **high risk and low activity levels**.  
- ❤️ Observe correlations between **physical activity** and **heart health**.  
- 🧾 Help clinicians gain **data-driven insights** for patient prioritization.  

---

## 🎓 Learning Outcomes  

- Applied **data wrangling and feature integration** using Python Pandas.  
- Created **interactive healthcare dashboards** using Power BI.  
- Demonstrated **end-to-end workflow** from raw data → visualization.  

---

## 🗂 Project Structure  


---

## 👤 Author  

**Ruthik Siva Manikanta Bodicherla**  
*Data Science & ML Enthusiast | Healthcare Analytics Learner*  


---

⭐ *If you found this project useful, consider giving it a star on GitHub!* 🌟
