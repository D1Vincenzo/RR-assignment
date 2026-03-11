import pandas as pd
import json
import os
import matplotlib.pyplot as plt

# 1. Load metadata
with open('data/metadata.json', 'r') as f:
    metadata = json.load(f)
# Assume metadata.json contains a conversion factor such as 'pixel_to_um'.
# If not, adjust this based on your actual conversion logic.
conversion_factor = metadata.get('conversion_factor', 1.0) 

# Get all CSV files to process
files = [f for f in os.listdir('data') if f.endswith('.csv')]
summary_results = []

# Create output directories
os.makedirs('processed_data', exist_ok=True)
os.makedirs('results', exist_ok=True)

for file_name in files:
    # 2. Read raw data
    df = pd.read_csv(f'data/{file_name}')
    
    # 4a. Preprocess: compute diameter (unit: um)
    df['diameter_um'] = df.iloc[:, 0] * conversion_factor 
    
    # 4b. Save preprocessed data
    processed_path = f'processed_data/{file_name.replace(".csv", "_processed.csv")}'
    df.to_csv(processed_path, index=False)
    
    summary_results = []
    
    # 5a. Analyze: compute min, max, and median
    min_d = df['diameter_um'].min()
    max_d = df['diameter_um'].max()
    median_d = df['diameter_um'].median()
    
    summary_results.append({
        'file': file_name,
        'min': min_d,
        'max': max_d,
        'median': median_d
    })
    
    # 5b. Plot histogram
    plt.figure(figsize=(8, 6))
    plt.hist(df['diameter_um'], bins=15, color='skyblue', edgecolor='black')
    plt.title(f'Diameter Distribution - {file_name}')
    plt.xlabel('Diameter (μm)')
    plt.ylabel('Frequency')
    
    # 5c. Save figure
    plt.savefig(f'results/{file_name.replace(".csv", ".png")}')
    plt.close()
    
    # 5d. Save summary table
    summary_df = pd.DataFrame(summary_results)
    summary_df.to_csv('results/summary_table.csv', index=False)

    print("Analysis complete. Please check the processed_data and results folders.")