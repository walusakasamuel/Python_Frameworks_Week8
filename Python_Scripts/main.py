# main.py
"""
CORD-19 COVID-19 Research Analysis
Main script to run the complete analysis pipeline
"""

import pandas as pd
import sys
import os

def main():
    print("="*60)
    print("CORD-19 COVID-19 RESEARCH ANALYSIS")
    print("="*60)
    
    # Step 1: Data Loading and Exploration
    print("\n📊 STEP 1: LOADING AND EXPLORING DATA")
    print("-"*40)
    
    from exploration import load_and_explore_data
    df_raw = load_and_explore_data()
    
    # Step 2: Data Cleaning
    print("\n\n🧹 STEP 2: CLEANING AND PREPARING DATA")
    print("-"*40)
    
    from cleaning import clean_and_prepare_data, explore_clean_data
    df_clean = clean_and_prepare_data(df_raw)
    df_clean = explore_clean_data(df_clean)
    
    # Step 3: Analysis and Visualization
    print("\n\n📈 STEP 3: ANALYZING AND VISUALIZING DATA")
    print("-"*40)
    
    from analysis_visualization import (
        analyze_publication_trends,
        analyze_top_journals,
        analyze_word_frequencies,
        create_visualizations,
        save_analysis_results
    )
    
    # Perform analyses
    year_counts = analyze_publication_trends(df_clean)
    journal_counts = analyze_top_journals(df_clean, top_n=15)
    word_counts = analyze_word_frequencies(df_clean, column='title', top_n=30)
    
    # Create visualizations
    create_visualizations(df_clean, year_counts, journal_counts, word_counts)
    
    # Save results
    save_analysis_results(df_clean, year_counts, journal_counts, word_counts)
    
    # Step 4: Streamlit App
    print("\n\n🚀 STEP 4: STREAMLIT APPLICATION")
    print("-"*40)
    
    print("\nTo run the Streamlit application:")
    print("1. Make sure you have Streamlit installed: pip install streamlit")
    print("2. Run the command: streamlit run app.py")
    print("3. Open your browser and go to http://localhost:8501")
    
    # Step 5: Summary
    print("\n\n✅ ANALYSIS COMPLETE!")
    print("="*60)
    print("\nGenerated Files:")
    print("  - cord19_cleaned.csv: Cleaned dataset")
    print("  - publications_by_year.csv: Yearly publication counts")
    print("  - top_journals.csv: Journal publication counts")
    print("  - word_frequencies.csv: Word frequency analysis")
    print("  - analysis_summary.txt: Summary report")
    print("  - cord19_analysis.png: Visualization dashboard")
    print("\nNext Steps:")
    print("  1. Run 'streamlit run app.py' to launch the interactive dashboard")
    print("  2. Explore the generated CSV files for detailed analysis")
    print("  3. Check the visualizations in cord19_analysis.png")

if __name__ == "__main__":
    main()