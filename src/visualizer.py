import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def apply_premium_style():
    """
    Applies a premium, modern dark-slate aesthetic to matplotlib and seaborn plots.
    """
    sns.set_theme(style="darkgrid")
    
    # Custom color palette (Slate / Neon Tech theme)
    plt.rcParams.update({
        'figure.facecolor': '#0F172A',      # Tailwind slate-900
        'axes.facecolor': '#1E293B',        # Tailwind slate-800
        'axes.edgecolor': '#475569',        # Tailwind slate-600
        'axes.labelcolor': '#F8FAFC',       # White-ish slate-50
        'xtick.color': '#94A3B8',           # Grey slate-400
        'ytick.color': '#94A3B8',
        'grid.color': '#334155',            # Dark grid slate-700
        'text.color': '#F8FAFC',            # Text white
        'font.family': 'sans-serif',
        'font.sans-serif': ['DejaVu Sans', 'Arial', 'Helvetica'],
        'figure.titlesize': 16,
        'axes.titlesize': 14,
        'axes.labelsize': 12,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
    })

# Tailored color palette
COLOR_PRIMARY = '#06B6D4'   # Neon Cyan
COLOR_SECONDARY = '#8B5CF6' # Neon Purple
COLOR_ACCENT = '#F43F5E'    # Rose Coral
COLOR_MUTED = '#64748B'     # Slate Grey
PALETTE_TECH = [COLOR_PRIMARY, COLOR_SECONDARY, COLOR_ACCENT, '#10B981', '#F59E0B', '#3B82F6']

def generate_visualizations(processed_dir="data/processed", output_dir="reports/figures"):
    """
    Generates and saves the 7 required professional visualizations using Matplotlib & Seaborn.
    """
    os.makedirs(output_dir, exist_ok=True)
    apply_premium_style()
    
    print("Loading cleaned data for plotting...")
    jobs_df = pd.read_csv(os.path.join(processed_dir, "cleaned_ai_jobs.csv"))
    skills_df = pd.read_csv(os.path.join(processed_dir, "cleaned_skills_demand.csv"))
    trends_df = pd.read_csv(os.path.join(processed_dir, "cleaned_country_ai_trends.csv"))
    
    # Sort categories for proper chart rendering
    jobs_df["experience_level"] = pd.Categorical(jobs_df["experience_level"], categories=["Entry", "Mid", "Senior"], ordered=True)
    jobs_df["company_size"] = pd.Categorical(jobs_df["company_size"], categories=["Small", "Medium", "Large"], ordered=True)
    
    # -------------------------------------------------------------
    # 1. SALARY DISTRIBUTION ANALYSIS (Histogram + KDE)
    # -------------------------------------------------------------
    print("Plotting Chart 1: Salary Distribution...")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(data=jobs_df, x="salary_avg_usd", kde=True, color=COLOR_PRIMARY, 
                 edgecolor="#0F172A", linewidth=1.5, alpha=0.7, ax=ax)
    
    mean_val = jobs_df["salary_avg_usd"].mean()
    median_val = jobs_df["salary_avg_usd"].median()
    
    ax.axvline(mean_val, color=COLOR_ACCENT, linestyle="--", linewidth=2, label=f"Mean: ${mean_val:,.0f}")
    ax.axvline(median_val, color=COLOR_SECONDARY, linestyle="-.", linewidth=2, label=f"Median: ${median_val:,.0f}")
    
    ax.set_title("Global Salary Distribution in AI & Data Science", pad=20, weight="bold")
    ax.set_xlabel("Average Annual Salary (USD)", labelpad=10)
    ax.set_ylabel("Number of Postings (Frequency)", labelpad=10)
    ax.get_xaxis().set_major_formatter(plt.FuncFormatter(lambda x, loc: f"${int(x/1000)}k"))
    ax.legend(facecolor="#1E293B", edgecolor="#475569")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "salary_distribution.png"), dpi=150, facecolor=fig.get_facecolor())
    plt.close()

    # -------------------------------------------------------------
    # 2. COUNTRY-WISE SALARY COMPARISON (Boxplot)
    # -------------------------------------------------------------
    print("Plotting Chart 2: Country-Wise Salary Comparison...")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Order countries by median salary
    country_order = jobs_df.groupby("country")["salary_avg_usd"].median().sort_values(ascending=False).index
    
    sns.boxplot(data=jobs_df, x="country", y="salary_avg_usd", order=country_order, 
                hue="country", palette=PALETTE_TECH, legend=False, width=0.6, 
                flierprops={"markerfacecolor": COLOR_ACCENT, "markeredgecolor": "none", "markersize": 4}, ax=ax)
    
    ax.set_title("AI & Data Science Salary Ranges by Country", pad=20, weight="bold")
    ax.set_xlabel("Country", labelpad=10)
    ax.set_ylabel("Annual Salary (USD)", labelpad=10)
    ax.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda y, loc: f"${int(y/1000)}k"))
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "country_salaries.png"), dpi=150, facecolor=fig.get_facecolor())
    plt.close()

    # -------------------------------------------------------------
    # 3. REMOTE VS ONSITE JOBS (Countplot)
    # -------------------------------------------------------------
    print("Plotting Chart 3: Remote vs Onsite Jobs...")
    fig, ax = plt.subplots(figsize=(8, 6))
    
    remote_counts = jobs_df["remote_type"].value_counts()
    
    sns.barplot(x=remote_counts.index, y=remote_counts.values, hue=remote_counts.index, palette=[COLOR_PRIMARY, COLOR_SECONDARY, COLOR_ACCENT], legend=False, ax=ax)
    
    # Add values on top of bars
    for i, val in enumerate(remote_counts.values):
        pct = (val / len(jobs_df)) * 100
        ax.text(i, val + 500, f"{val:,}\n({pct:.1f}%)", ha="center", va="bottom", color="#F8FAFC", fontsize=10, weight="semibold")
        
    ax.set_title("Hiring Volume by Workspace Setting (Remote vs Onsite)", pad=20, weight="bold")
    ax.set_xlabel("Work Setting", labelpad=10)
    ax.set_ylabel("Number of Postings", labelpad=10)
    ax.set_ylim(0, max(remote_counts.values) * 1.15)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "remote_vs_onsite.png"), dpi=150, facecolor=fig.get_facecolor())
    plt.close()

    # -------------------------------------------------------------
    # 4. MOST DEMANDED SKILLS (Horizontal Bar Chart)
    # -------------------------------------------------------------
    print("Plotting Chart 4: Skills Demand...")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    top_skills_df = skills_df["skill"].value_counts().head(10).reset_index()
    top_skills_df.columns = ["skill", "count"]
    
    # Map category to skills for color representation
    skill_categories = skills_df.groupby("skill")["skill_category"].first().reset_index()
    top_skills_df = top_skills_df.merge(skill_categories, on="skill", how="left")
    
    sns.barplot(data=top_skills_df, x="count", y="skill", hue="skill_category", palette=PALETTE_TECH[:3], dodge=False, ax=ax)
    
    # Add counts to the right of bars
    for i, count in enumerate(top_skills_df["count"]):
        ax.text(count + 300, i, f"{count:,}", ha="left", va="center", color="#F8FAFC", fontsize=10, weight="semibold")
        
    ax.set_title("Top 10 Most Demanded Technical Skills in AI/Data Science", pad=20, weight="bold")
    ax.set_xlabel("Number of Job Postings", labelpad=10)
    ax.set_ylabel("Skill", labelpad=10)
    ax.legend(title="Skill Category", facecolor="#1E293B", edgecolor="#475569", title_fontsize=11)
    ax.set_xlim(0, max(top_skills_df["count"]) * 1.12)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "skills_demand.png"), dpi=150, facecolor=fig.get_facecolor())
    plt.close()

    # -------------------------------------------------------------
    # 5. EXPERIENCE-LEVEL SALARY COMPARISON (Boxplot + Strip plot)
    # -------------------------------------------------------------
    print("Plotting Chart 5: Experience-Level Salary Comparison...")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    sns.boxplot(data=jobs_df, x="experience_level", y="salary_avg_usd", hue="experience_level", palette=PALETTE_TECH[2:5], legend=False, width=0.5, ax=ax)
    
    ax.set_title("Salary Dispersal by Experience Level", pad=20, weight="bold")
    ax.set_xlabel("Experience Level", labelpad=10)
    ax.set_ylabel("Annual Salary (USD)", labelpad=10)
    ax.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda y, loc: f"${int(y/1000)}k"))
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "experience_salary.png"), dpi=150, facecolor=fig.get_facecolor())
    plt.close()

    # -------------------------------------------------------------
    # 6. COMPANY SIZE ANALYSIS (Countplot)
    # -------------------------------------------------------------
    print("Plotting Chart 6: Company Size Analysis...")
    fig, ax = plt.subplots(figsize=(8, 6))
    
    size_counts = jobs_df["company_size"].value_counts().reindex(["Small", "Medium", "Large"])
    
    sns.barplot(x=size_counts.index, y=size_counts.values, hue=size_counts.index, palette="crest_r", legend=False, ax=ax)
    
    # Add values on top of bars
    for i, val in enumerate(size_counts.values):
        pct = (val / len(jobs_df)) * 100
        ax.text(i, val + 400, f"{val:,}\n({pct:.1f}%)", ha="center", va="bottom", color="#F8FAFC", fontsize=10, weight="semibold")
        
    ax.set_title("AI Job Distribution by Company Size", pad=20, weight="bold")
    ax.set_xlabel("Company Size", labelpad=10)
    ax.set_ylabel("Number of Postings", labelpad=10)
    ax.set_ylim(0, max(size_counts.values) * 1.15)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "company_size_distribution.png"), dpi=150, facecolor=fig.get_facecolor())
    plt.close()

    # -------------------------------------------------------------
    # 7. SALARY TRENDS OVER YEARS (Line Chart)
    # -------------------------------------------------------------
    print("Plotting Chart 7: Salary Trends Over Years...")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Calculate yearly stats
    yearly_stats = jobs_df.groupby("posted_year")["salary_avg_usd"].agg(["mean", "median"]).reset_index()
    
    sns.lineplot(data=yearly_stats, x="posted_year", y="mean", marker="o", markersize=8, 
                 linewidth=3, color=COLOR_PRIMARY, label="Average Salary", ax=ax)
    
    sns.lineplot(data=yearly_stats, x="posted_year", y="median", marker="s", markersize=8, 
                 linewidth=3, color=COLOR_SECONDARY, linestyle="--", label="Median Salary", ax=ax)
    
    # Annotate points with dollar values
    for i, row in yearly_stats.iterrows():
        ax.text(row["posted_year"], row["mean"] + 1000, f"${row['mean']/1000:.1f}k", 
                ha="center", va="bottom", color="#F8FAFC", fontsize=9, weight="bold")
        
    ax.set_title("Global AI/Data Science Salary Trends (2020 - 2026)", pad=20, weight="bold")
    ax.set_xlabel("Year of Job Posting", labelpad=10)
    ax.set_ylabel("Annual Salary (USD)", labelpad=10)
    ax.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda y, loc: f"${int(y/1000)}k"))
    ax.set_xticks(yearly_stats["posted_year"])
    ax.legend(facecolor="#1E293B", edgecolor="#475569")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "salary_trends.png"), dpi=150, facecolor=fig.get_facecolor())
    plt.close()
    
    print(f"All 7 visualizations generated successfully and saved in '{output_dir}'.")

if __name__ == "__main__":
    generate_visualizations()
