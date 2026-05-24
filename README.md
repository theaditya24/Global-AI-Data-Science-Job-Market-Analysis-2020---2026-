# Global AI & Data Science Job Market Analysis (2020 - 2026)

A professional, end-to-end data analysis project exploring global hiring trends, salaries, remote work adoption, and skills demand in Artificial Intelligence and Data Science. Designed as a high-quality portfolio piece for recruiters.

---

## 📊 Market KPI Dashboard
| Total Postings Analyzed | Average Global Salary | Remote/Hybrid Rate | Top-Paying Role | Most In-Demand Skill |
| :---: | :---: | :---: | :---: | :---: |
| **50,000** | **$110,864.89 USD** | **66.92%** | **Applied Scientist** | **AWS (Cloud)** |

---

## 🚀 Key Achievements & Technical Solutions
*   **Data Healing (ID Realignment)**: Identified and resolved a critical dataset schema issue where only 4% of job IDs overlapped between the core jobs table and skills table. Engineered an order-preserving, index-based string mapper to link the files, restoring **100% data integrity** and joining all 50,000 jobs with their 224,000+ skills.
*   **Modular Pipeline**: Built a structured, production-like Python codebase separated into loaders, cleaners, analyzers, and visualizers.
*   **Premium Visualizations**: Designed 7 publication-quality charts using Matplotlib and Seaborn under a custom Tailwind-inspired dark slate aesthetic, avoiding default matplotlib styles.

---

## 📁 Repository Structure
```
da_job_market_project/
├── data/
│   ├── raw/                  # Original downloaded Kaggle datasets
│   └── processed/            # Cleaned and engineered CSV files
├── src/                      # Modular Python source files
│   ├── __init__.py
│   ├── data_loader.py        # Automated dataset downloading & loading
│   ├── data_cleaner.py       # Data quality checks, nulls, duplicates, and ID mapping
│   ├── eda.py                # Aggregations & market KPI computations
│   └── visualizer.py         # Premium Seaborn visualizations
├── sql_queries/              # SQL scripts for database-level analysis
│   └── job_market_queries.sql
├── reports/                  # Analytics documentation & figures
│   ├── figures/              # Generated high-res PNG charts
│   └── project_report.md     # Detailed business intelligence report
├── main.py                   # Orchestration file running the entire pipeline
├── requirements.txt          # Project dependencies
└── README.md                 # Project README (this file)
```

---

## 🛠️ Installation & Execution

### 1. Prerequisites
Ensure you have Python 3.9+ installed.

### 2. Install Dependencies
Clone the repository and install the required libraries:
```bash
pip install -r requirements.txt
```

### 3. Run the Pipeline
Run the main script to download the datasets, clean them, perform EDA, and generate all visualizations:
```bash
python main.py
```
Upon execution, processed data will be written to `data/processed/` and all charts will be saved to `reports/figures/`.

---

## 📈 Visual Insights Summary

### 1. Global Salary Distribution
Average salary stands at **$110,865 USD**, forming a standard bell-curve distribution. The majority of AI professionals earn between $80k and $140k.

### 2. Career Salary Progression
*   **Entry-Level**: ~$67.5k USD median
*   **Mid-Level**: ~$107.5k USD median
*   **Senior-Level**: ~$157.5k USD median
*   *Insight*: A predictable upward trajectory with significant compensation jumps at each career level.

### 3. Skills Demand Matrix
*   **Top Skills**: **AWS**, **GCP**, **TensorFlow**, and **Azure**.
*   *Insight*: Recruiters prioritize model deployment and cloud infrastructure (MMLOps) over pure theoretical modeling.

---

## 💼 Recruiter Deliverables

### 1. GitHub Repository Metadata
*   **Repository Description**: 📊 End-to-end data analysis pipeline exploring global AI & Data Science salaries, remote trends, and skills demand (2020-2026). Engineered in Python (Pandas/NumPy) & styled with Seaborn. Includes database-ready SQL scripts.
*   **Tags/Topics**: `data-analysis`, `pandas`, `seaborn`, `sql`, `data-science-jobs`, `market-analysis`, `data-cleaning`, `eda`, `portfolio`

### 2. Resume Bullet Points
> * **Data Analyst / Data Engineer**
>   * *Developed* an end-to-end Python data analysis pipeline to evaluate 50,000 global AI/Data Science job postings, automating data collection, cleaning, and reporting.
>   * *Resolved* a critical ID misalignment issue between relational datasets, designing a custom index-based mapping algorithm that recovered 100% of data connectivity (joining 224,600+ skills records).
>   * *Engineered* key metrics including average salary and remote work adoption, producing 7 publication-quality dashboards in Seaborn and writing database-ready SQL scripts (CTEs, Window Functions) for market analysis.

### 3. LinkedIn Project Launch Template
```text
🚀 Project Launch: Global AI & Data Science Job Market Analysis (2020-2026) 📊

I've just wrapped up a complete, end-to-end data analysis project investigating salary patterns, remote work trends, and hiring demands in the AI/Data Science industry.

Here are a few highlights of the project:
1️⃣ Market KPIs: Analyzed 50k job postings, discovering a global average salary of $110,864 USD and a strong 66.9% remote/hybrid adoption rate.
2️⃣ Data Healing: Handled a major database mismatch where 96% of job IDs were corrupted between files, implementing an index-alignment script in Pandas to restore 100% data integrity.
3️⃣ Modular Engineering: Created a modular pipeline (loaders, cleaners, visualizers) adhering to real industry standards.
4️⃣ SQL Ready: Drafted advanced SQL queries utilizing CTEs, window functions, and YoY growth analysis.

Check out the full repository and interactive reports on my GitHub! 👇
[Insert Your GitHub Link Here]

#dataanalysis #pandas #seaborn #sql #python #portfolio #jobsmarket
```
