# cleaning.py
import pandas as pd
import numpy as np
from datetime import datetime

def clean_and_prepare_data(df):
    """Clean and prepare the CORD-19 dataset for analysis"""
    
    print("\n" + "="*50)
    print("DATA CLEANING AND PREPARATION")
    print("="*50)
    
    # Create a copy to avoid modifying original
    df_clean = df.copy()
    
    # 1. Handle missing values
    print("\n1. Handling missing values...")
    
    # Check initial missing values
    initial_missing = df_clean.isnull().sum().sum()
    print(f"   Total missing values before cleaning: {initial_missing}")
    
    # For title - we cannot analyze papers without titles
    rows_before = len(df_clean)
    df_clean = df_clean.dropna(subset=['title'])
    rows_after = len(df_clean)
    print(f"   Removed {rows_before - rows_after} rows with missing titles")
    
    # For abstract - fill with empty string for word count analysis
    df_clean['abstract'] = df_clean['abstract'].fillna('')
    
    # For journal - create 'Unknown' category
    df_clean['journal'] = df_clean['journal'].fillna('Unknown')
    
    # 2. Convert and extract date information
    print("\n2. Processing dates...")
    
    if 'publish_time' in df_clean.columns:
        # Ensure publish_time is datetime
        df_clean['publish_time'] = pd.to_datetime(
            df_clean['publish_time'], 
            errors='coerce'
        )
        
        # Extract year, month, and quarter
        df_clean['publication_year'] = df_clean['publish_time'].dt.year
        df_clean['publication_month'] = df_clean['publish_time'].dt.month
        df_clean['publication_quarter'] = df_clean['publish_time'].dt.quarter
        
        # Handle invalid dates
        invalid_dates = df_clean['publish_time'].isnull().sum()
        print(f"   Found {invalid_dates} rows with invalid dates")
    
    # 3. Create new features
    print("\n3. Creating new features...")
    
    # Abstract word count
    df_clean['abstract_word_count'] = df_clean['abstract'].apply(
        lambda x: len(str(x).split())
    )
    
    # Title word count
    df_clean['title_word_count'] = df_clean['title'].apply(
        lambda x: len(str(x).split())
    )
    
    # Has abstract flag
    df_clean['has_abstract'] = df_clean['abstract'].apply(
        lambda x: len(str(x).strip()) > 0
    )
    
    # Extract source type if available
    if 'source_x' in df_clean.columns:
        df_clean['source_type'] = df_clean['source_x'].fillna('Unknown')
    
    # 4. Remove duplicates
    print("\n4. Removing duplicates...")
    rows_before = len(df_clean)
    
    # Remove exact duplicates
    df_clean = df_clean.drop_duplicates(subset=['title'], keep='first')
    
    # Remove near-duplicates based on title similarity (simplified)
    df_clean = df_clean.drop_duplicates(
        subset=['title'], 
        keep='first'
    )
    
    rows_after = len(df_clean)
    print(f"   Removed {rows_before - rows_after} duplicate rows")
    
    # 5. Filter data for COVID-19 relevance
    print("\n5. Filtering for COVID-19 relevant papers...")
    rows_before = len(df_clean)
    
    # Keywords related to COVID-19
    covid_keywords = [
        'covid', 'coronavirus', 'sars-cov-2', 'pandemic',
        '2019-ncov', 'covid-19', 'covid19'
    ]
    
    # Create a mask for papers with COVID-19 related terms
    def contains_covid_keywords(text):
        if pd.isna(text):
            return False
        text_lower = str(text).lower()
        return any(keyword in text_lower for keyword in covid_keywords)
    
    df_clean['is_covid_related'] = df_clean['title'].apply(contains_covid_keywords) | \
                                  df_clean['abstract'].apply(contains_covid_keywords)
    
    # Keep only COVID-19 related papers for analysis
    df_covid = df_clean[df_clean['is_covid_related']].copy()
    rows_after = len(df_covid)
    
    print(f"   Found {rows_after} COVID-19 related papers "
          f"({rows_after/rows_before*100:.1f}% of total)")
    
    # 6. Summary of cleaning
    print("\n" + "-"*50)
    print("CLEANING SUMMARY")
    print("-"*50)
    print(f"Original rows: {len(df)}")
    print(f"After cleaning: {len(df_covid)}")
    print(f"Rows removed: {len(df) - len(df_covid)}")
    
    # Check missing values after cleaning
    print("\nMissing values in important columns after cleaning:")
    important_cols = ['title', 'abstract', 'journal', 'publication_year']
    for col in important_cols:
        if col in df_covid.columns:
            missing = df_covid[col].isnull().sum()
            percentage = (missing / len(df_covid)) * 100
            print(f"  {col}: {missing} missing ({percentage:.2f}%)")
    
    return df_covid

def explore_clean_data(df_clean):
    """Explore the cleaned dataset"""
    
    print("\n" + "="*50)
    print("EXPLORING CLEANED DATA")
    print("="*50)
    
    # Basic information
    print(f"\nDataset shape: {df_clean.shape}")
    print(f"Columns: {', '.join(df_clean.columns.tolist())}")
    
    # Publication years distribution
    if 'publication_year' in df_clean.columns:
        print(f"\nPublication years:")
        year_counts = df_clean['publication_year'].value_counts().sort_index()
        for year, count in year_counts.items():
            if not pd.isna(year):
                print(f"  {int(year)}: {count} papers")
    
    # Journal distribution
    if 'journal' in df_clean.columns:
        print(f"\nTop 10 journals:")
        top_journals = df_clean['journal'].value_counts().head(10)
        for journal, count in top_journals.items():
            print(f"  {journal}: {count} papers")
    
    # Abstract statistics
    if 'abstract_word_count' in df_clean.columns:
        print(f"\nAbstract statistics (words):")
        print(f"  Mean: {df_clean['abstract_word_count'].mean():.1f}")
        print(f"  Median: {df_clean['abstract_word_count'].median():.1f}")
        print(f"  Min: {df_clean['abstract_word_count'].min():.1f}")
        print(f"  Max: {df_clean['abstract_word_count'].max():.1f}")
    
    return df_clean