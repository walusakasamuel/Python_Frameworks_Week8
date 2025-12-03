# exploration.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

# Set style for visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def load_and_explore_data():
    """Load the CORD-19 metadata and perform basic exploration"""
    
    # Try to load the data
    try:
        print("Loading metadata.csv...")
        # Note: Since the file is large, we'll use optimized reading
        df = pd.read_csv('metadata.csv', 
                         low_memory=False,
                         parse_dates=['publish_time'],
                         infer_datetime_format=True,
                         dayfirst=False)
        print("Data loaded successfully!")
    except FileNotFoundError:
        print("Error: metadata.csv not found in current directory.")
        print("Please download it from Kaggle: https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge")
        print("For this assignment, we'll create a sample dataset for demonstration.")
        # Create sample data for testing
        return create_sample_data()
    
    # Basic exploration
    print(f"\n=== Data Shape ===")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
    
    print(f"\n=== First 5 Rows ===")
    print(df.head())
    
    print(f"\n=== Column Names ===")
    print(df.columns.tolist())
    
    print(f"\n=== Data Types ===")
    print(df.dtypes)
    
    print(f"\n=== Basic Statistics ===")
    print(df.describe(include='all'))
    
    print(f"\n=== Missing Values ===")
    missing_values = df.isnull().sum()
    missing_percentage = (missing_values / len(df)) * 100
    missing_df = pd.DataFrame({
        'missing_count': missing_values,
        'missing_percentage': missing_percentage
    }).sort_values('missing_count', ascending=False)
    
    print(missing_df.head(15))
    
    # Check specific important columns
    important_cols = ['title', 'abstract', 'journal', 'publish_time', 'authors']
    print(f"\n=== Missing Values in Important Columns ===")
    for col in important_cols:
        if col in df.columns:
            missing = df[col].isnull().sum()
            percentage = (missing / len(df)) * 100
            print(f"{col}: {missing} missing ({percentage:.2f}%)")
    
    return df

def create_sample_data():
    """Create sample data for testing if metadata.csv is not available"""
    print("Creating sample dataset for demonstration...")
    
    # Create sample data
    dates = pd.date_range('2020-01-01', '2022-12-31', freq='D')
    n_samples = 1000
    
    data = {
        'title': [f'COVID-19 Research Paper {i}' for i in range(n_samples)],
        'abstract': [f'This is abstract for paper {i} about coronavirus pandemic.' for i in range(n_samples)],
        'journal': np.random.choice(['Nature', 'Science', 'Lancet', 'NEJM', 'JAMA'], n_samples),
        'publish_time': np.random.choice(dates, n_samples),
        'authors': [f'Author {i}, Author {i+1}' for i in range(n_samples)],
        'source_x': np.random.choice(['PubMed', 'Elsevier', 'arXiv'], n_samples),
        'has_pdf_parse': np.random.choice([True, False], n_samples),
        'has_pmc_xml_parse': np.random.choice([True, False], n_samples),
        'cord_uid': [f'uid_{i}' for i in range(n_samples)]
    }
    
    # Add some missing values
    for col in ['abstract', 'journal']:
        mask = np.random.rand(n_samples) < 0.1  # 10% missing
        data[col] = np.where(mask, None, data[col])
    
    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    df = load_and_explore_data()