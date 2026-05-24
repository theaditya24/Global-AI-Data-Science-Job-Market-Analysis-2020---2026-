import os
import sys

# Ensure project root is in python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data_loader import load_data
from src.data_cleaner import clean_data
from src.eda import run_eda
from src.visualizer import generate_visualizations

def run_project_pipeline():
    """
    Orchestrates the entire data analysis project pipeline.
    1. Downloads & loads raw data
    2. Cleans raw data and maps mismatched job_ids
    3. Runs Exploratory Data Analysis & prints KPIs
    4. Generates premium visualizations
    """
    print("="*60)
    print("   STARTING GLOBAL AI & DATA SCIENCE JOB MARKET ANALYSIS PIPELINE   ")
    print("="*60)
    
    # Define directories
    raw_dir = "data/raw"
    processed_dir = "data/processed"
    figures_dir = "reports/figures"
    
    # Phase 1: Load Data
    print("\n[PHASE 1] Loading Dataset...")
    load_data(raw_data_dir=raw_dir)
    
    # Phase 2: Clean Data & Heal IDs
    print("\n[PHASE 2] Cleaning & Healing Dataset...")
    clean_data(raw_dir=raw_dir, processed_dir=processed_dir)
    
    # Phase 3: Run EDA & Compute KPIs
    print("\n[PHASE 3] Running Exploratory Data Analysis...")
    eda_summary = run_eda(processed_dir=processed_dir)
    
    # Phase 4: Generate Visualizations
    print("\n[PHASE 4] Generating Data Visualizations...")
    generate_visualizations(processed_dir=processed_dir, output_dir=figures_dir)
    
    print("\n" + "="*60)
    print("   PIPELINE EXECUTED SUCCESSFULLY! ALL DELIVERABLES GENERATED.  ")
    print("="*60)

if __name__ == "__main__":
    run_project_pipeline()
