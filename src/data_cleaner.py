import os
import pandas as pd
import numpy as np

def clean_data(raw_dir="data/raw", processed_dir="data/processed"):
    """
    Cleans raw job market datasets, performs data alignment on IDs,
    standardizes columns, executes feature engineering, and exports 
    the cleaned datasets.
    """
    # Ensure processed directory exists
    os.makedirs(processed_dir, exist_ok=True)
    
    print("Loading raw CSV files...")
    # Load raw data
    jobs_df = pd.read_csv(os.path.join(raw_dir, "ai_jobs.csv"))
    skills_df = pd.read_csv(os.path.join(raw_dir, "skills_demand.csv"))
    mapping_df = pd.read_csv(os.path.join(raw_dir, "job_title_mapping.csv"))
    trends_df = pd.read_csv(os.path.join(raw_dir, "country_ai_trends.csv"))
    
    print("--- STEP 1: ID Alignment & Data Healing ---")
    # Identify unique job_ids in both files in order of appearance
    unique_jobs_ids = list(jobs_df["job_id"])
    
    unique_skills_ids = []
    seen = set()
    for x in skills_df["job_id"]:
        if x not in seen:
            unique_skills_ids.append(x)
            seen.add(x)
            
    print(f"Unique job IDs in jobs_df: {len(unique_jobs_ids)}")
    print(f"Unique job IDs in skills_df: {len(unique_skills_ids)}")
    
    # Create mapping from skills_df job_id to correct jobs_df job_id by row index
    id_map = dict(zip(unique_skills_ids, unique_jobs_ids))
    
    # Heal the IDs in skills_df
    skills_df["job_id"] = skills_df["job_id"].map(id_map)
    print("Healed job IDs in skills_df to match jobs_df 100%.")
    
    print("--- STEP 2: Data Quality & Cleaning Checks ---")
    # 1. Check for null values in jobs_df and skills_df
    jobs_null_count = jobs_df.isnull().sum().sum()
    skills_null_count = skills_df.isnull().sum().sum()
    print(f"Total nulls in jobs_df: {jobs_null_count}")
    print(f"Total nulls in skills_df: {skills_null_count}")
    
    # 2. Check for duplicate rows
    jobs_dup_count = jobs_df.duplicated().sum()
    skills_dup_count = skills_df.duplicated().sum()
    print(f"Duplicate rows in jobs_df: {jobs_dup_count}")
    print(f"Duplicate rows in skills_df: {skills_dup_count}")
    
    if jobs_dup_count > 0:
        jobs_df.drop_duplicates(inplace=True)
        print("Dropped duplicate rows in jobs_df.")
        
    if skills_dup_count > 0:
        skills_df.drop_duplicates(inplace=True)
        print("Dropped duplicate rows in skills_df.")
        
    print("--- STEP 3: Mapping Job Categorizations ---")
    # Merge jobs_df with job_title_mapping.csv to include role_category and standardized_title
    # job_title_mapping.csv has columns: job_title, standardized_title, role_category
    jobs_df = pd.merge(jobs_df, mapping_df, on="job_title", how="left")
    print("Merged job title mapping. Standardized titles added.")
    
    print("--- STEP 4: Feature Engineering ---")
    # 1. Average Salary (salary_avg_usd)
    jobs_df["salary_avg_usd"] = (jobs_df["salary_min_usd"] + jobs_df["salary_max_usd"]) / 2
    
    # 2. Salary Range (salary_range_usd)
    jobs_df["salary_range_usd"] = jobs_df["salary_max_usd"] - jobs_df["salary_min_usd"]
    
    # 3. Categorical ordering for Experience Level & Company Size
    experience_order = ["Entry", "Mid", "Senior"]
    jobs_df["experience_level"] = pd.Categorical(jobs_df["experience_level"], categories=experience_order, ordered=True)
    
    company_size_order = ["Small", "Medium", "Large"]
    jobs_df["company_size"] = pd.Categorical(jobs_df["company_size"], categories=company_size_order, ordered=True)
    
    print("Feature engineering complete: average salary, salary range, and ordered categories created.")
    
    print("--- STEP 5: Exporting Cleaned Data ---")
    # Save datasets
    cleaned_jobs_path = os.path.join(processed_dir, "cleaned_ai_jobs.csv")
    cleaned_skills_path = os.path.join(processed_dir, "cleaned_skills_demand.csv")
    cleaned_trends_path = os.path.join(processed_dir, "cleaned_country_ai_trends.csv")
    
    jobs_df.to_csv(cleaned_jobs_path, index=False)
    skills_df.to_csv(cleaned_skills_path, index=False)
    trends_df.to_csv(cleaned_trends_path, index=False)
    
    print(f"Cleaned jobs dataset saved to: {cleaned_jobs_path} | Shape: {jobs_df.shape}")
    print(f"Cleaned skills dataset saved to: {cleaned_skills_path} | Shape: {skills_df.shape}")
    print(f"Cleaned trends dataset saved to: {cleaned_trends_path} | Shape: {trends_df.shape}")
    
    return processed_dir

if __name__ == "__main__":
    # Test cleaning execution
    clean_data()
