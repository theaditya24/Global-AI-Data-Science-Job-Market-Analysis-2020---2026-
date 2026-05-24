import os
import pandas as pd

def run_eda(processed_dir="data/processed"):
    """
    Performs Exploratory Data Analysis on the cleaned datasets,
    computes market KPIs, and prints key industry insights.
    """
    print("Loading cleaned datasets for EDA...")
    jobs_df = pd.read_csv(os.path.join(processed_dir, "cleaned_ai_jobs.csv"))
    skills_df = pd.read_csv(os.path.join(processed_dir, "cleaned_skills_demand.csv"))
    trends_df = pd.read_csv(os.path.join(processed_dir, "cleaned_country_ai_trends.csv"))
    
    # Calculate Key Performance Indicators (KPIs)
    total_jobs = len(jobs_df)
    avg_salary = jobs_df["salary_avg_usd"].mean()
    
    # Remote adoption rate
    remote_jobs_count = jobs_df[jobs_df["remote_type"] == "Remote"].shape[0]
    hybrid_jobs_count = jobs_df[jobs_df["remote_type"] == "Hybrid"].shape[0]
    remote_adoption_rate = ((remote_jobs_count + hybrid_jobs_count) / total_jobs) * 100
    
    # Top paying role
    salary_by_role = jobs_df.groupby("standardized_title")["salary_avg_usd"].mean().sort_values(ascending=False)
    top_paying_role = salary_by_role.index[0]
    top_paying_salary = salary_by_role.iloc[0]
    
    # Most in-demand skill
    top_skills = skills_df["skill"].value_counts()
    most_demanded_skill = top_skills.index[0]
    most_demanded_skill_count = top_skills.iloc[0]
    
    print("\n" + "="*50)
    print("      GLOBAL AI & DATA SCIENCE JOB MARKET KPIs      ")
    print("="*50)
    print(f"1. Total Job Postings Analyzed  : {total_jobs:,}")
    print(f"2. Average Global Salary        : ${avg_salary:,.2f} USD")
    print(f"3. Remote/Hybrid Adoption Rate  : {remote_adoption_rate:.2f}%")
    print(f"4. Highest Paying Role Category : {top_paying_role} (${top_paying_salary:,.2f} USD)")
    print(f"5. Most In-Demand Skill         : {most_demanded_skill} ({most_demanded_skill_count:,} postings)")
    print("="*50 + "\n")
    
    # Generate business aggregations for insights
    print("--- 1. Average Salary by Experience Level ---")
    salary_by_exp = jobs_df.groupby("experience_level")["salary_avg_usd"].mean().reindex(["Entry", "Mid", "Senior"])
    for exp, sal in salary_by_exp.items():
        print(f"  * {exp}: ${sal:,.2f} USD")
        
    print("\n--- 2. Job Distribution & Salary by Country ---")
    country_stats = jobs_df.groupby("country").agg(
        job_count=("job_id", "count"),
        average_salary=("salary_avg_usd", "mean")
    ).sort_values("job_count", ascending=False)
    print(country_stats.to_string())
    
    print("\n--- 3. Salary by Company Size ---")
    salary_by_size = jobs_df.groupby("company_size")["salary_avg_usd"].mean().reindex(["Small", "Medium", "Large"])
    for size, sal in salary_by_size.items():
        print(f"  * {size}: ${sal:,.2f} USD")
        
    print("\n--- 4. Market Demand by Industry (Top 5) ---")
    industry_stats = jobs_df.groupby("industry").agg(
        job_count=("job_id", "count"),
        average_salary=("salary_avg_usd", "mean")
    ).sort_values("job_count", ascending=False).head(5)
    print(industry_stats.to_string())
    
    print("\n--- 5. Top 10 Technical Skills Demand ---")
    top_10_skills = skills_df.groupby(["skill", "skill_category"]).size().reset_index(name="count").sort_values("count", ascending=False).head(10)
    print(top_10_skills.to_string(index=False))
    
    # Pack metrics into a dictionary for documentation and main pipeline
    eda_summary = {
        "total_jobs": total_jobs,
        "avg_salary": avg_salary,
        "remote_adoption_rate": remote_adoption_rate,
        "top_paying_role": top_paying_role,
        "top_paying_salary": top_paying_salary,
        "most_demanded_skill": most_demanded_skill,
        "most_demanded_skill_count": most_demanded_skill_count,
        "salary_by_exp": salary_by_exp.to_dict(),
        "country_stats": country_stats.to_dict(orient="index"),
        "salary_by_size": salary_by_size.to_dict(),
        "top_10_skills": top_10_skills.to_dict(orient="records")
    }
    
    return eda_summary

if __name__ == "__main__":
    run_eda()
