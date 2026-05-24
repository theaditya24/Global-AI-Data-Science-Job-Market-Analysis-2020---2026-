import os
import shutil
import kagglehub

def load_data(raw_data_dir="data/raw"):
    """
    Downloads the dataset from Kaggle using kagglehub and copies all
    downloaded CSV files into the project's local raw data directory.
    """
    # Ensure raw data directory exists
    os.makedirs(raw_data_dir, exist_ok=True)
    
    print("Fetching dataset from Kaggle...")
    # Download the dataset using kagglehub (returns path to cached files)
    cache_path = kagglehub.dataset_download("mann14/global-ai-and-data-science-job-market-20202026")
    print(f"Dataset downloaded/verified in cache at: {cache_path}")
    
    # Copy all files from cache to local raw data directory
    copied_files = []
    for file_name in os.listdir(cache_path):
        src_file = os.path.join(cache_path, file_name)
        dst_file = os.path.join(raw_data_dir, file_name)
        
        # We only copy files, not subdirectories
        if os.path.isfile(src_file):
            shutil.copy2(src_file, dst_file)
            copied_files.append(file_name)
            
    print(f"Successfully loaded {len(copied_files)} files into '{raw_data_dir}': {copied_files}")
    return raw_data_dir

if __name__ == "__main__":
    # Test loader execution
    load_data()
