# analysis_visualization.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

def analyze_publication_trends(df):
    """Analyze publication trends over time"""
    
    print("\n" + "="*50)
    print("PUBLICATION TRENDS ANALYSIS")
    print("="*50)
    
    # Check if we have publication year
    if 'publication_year' not in df.columns:
        print("Warning: publication_year column not found")
        return None
    
    # Count papers by year
    year_counts = df['publication_year'].value_counts().sort_index()
    
    # Remove NaN if any
    year_counts = year_counts[~year_counts.index.isna()]
    
    print(f"\nPublications by Year:")
    for year, count in year_counts.items():
        print(f"  {int(year)}: {count} papers")
    
    # Calculate growth rate
    if len(year_counts) > 1:
        years = sorted(year_counts.index)
        for i in range(1, len(years)):
            current = year_counts[years[i]]
            previous = year_counts[years[i-1]]
            growth = ((current - previous) / previous * 100) if previous > 0 else 0
            print(f"  Growth from {int(years[i-1])} to {int(years[i])}: {growth:.1f}%")
    
    return year_counts

def analyze_top_journals(df, top_n=10):
    """Analyze top journals publishing COVID-19 research"""
    
    print(f"\n\nTop {top_n} Journals:")
    if 'journal' not in df.columns:
        print("Warning: journal column not found")
        return None
    
    journal_counts = df['journal'].value_counts().head(top_n)
    
    for journal, count in journal_counts.items():
        percentage = (count / len(df)) * 100
        print(f"  {journal}: {count} papers ({percentage:.1f}%)")
    
    return journal_counts

def analyze_word_frequencies(df, column='title', top_n=20):
    """Analyze most frequent words in a column"""
    
    print(f"\n\nMost Frequent Words in {column.upper()}:")
    
    if column not in df.columns:
        print(f"Warning: {column} column not found")
        return None
    
    # Combine all text
    all_text = ' '.join(df[column].dropna().astype(str))
    
    # Clean and tokenize
    words = re.findall(r'\b[a-zA-Z]{3,}\b', all_text.lower())
    
    # Remove common stopwords
    stopwords = set([
        'the', 'and', 'of', 'in', 'to', 'a', 'for', 'on', 'with',
        'by', 'as', 'an', 'from', 'that', 'this', 'is', 'are',
        'was', 'were', 'be', 'been', 'have', 'has', 'had', 'but',
        'not', 'at', 'which', 'or', 'it', 'its', 'they', 'their',
        'what', 'how', 'if', 'then', 'than', 'so', 'no', 'yes',
        'can', 'could', 'will', 'would', 'should', 'may', 'might',
        'must', 'about', 'like', 'such', 'also', 'there', 'when',
        'where', 'who', 'whom', 'whose', 'why', 'these', 'those'
    ])
    
    # Filter words
    filtered_words = [word for word in words if word not in stopwords]
    
    # Count frequencies
    word_counts = Counter(filtered_words)
    
    # Get top N words
    top_words = word_counts.most_common(top_n)
    
    print(f"Top {top_n} words:")
    for word, count in top_words:
        print(f"  {word}: {count} times")
    
    return word_counts

def create_visualizations(df, year_counts, journal_counts, word_counts):
    """Create all visualizations"""
    
    print("\n" + "="*50)
    print("CREATING VISUALIZATIONS")
    print("="*50)
    
    # Create subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('CORD-19 COVID-19 Research Analysis', fontsize=16, fontweight='bold')
    
    # 1. Publications over time
    ax1 = axes[0, 0]
    if year_counts is not None and len(year_counts) > 0:
        years = [int(y) for y in year_counts.index]
        counts = year_counts.values
        
        bars = ax1.bar(range(len(years)), counts, color='skyblue', edgecolor='black')
        ax1.set_xlabel('Publication Year')
        ax1.set_ylabel('Number of Papers')
        ax1.set_title('Publications by Year', fontweight='bold')
        ax1.set_xticks(range(len(years)))
        ax1.set_xticklabels(years, rotation=45)
        
        # Add value labels on bars
        for bar, count in zip(bars, counts):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                    f'{count}', ha='center', va='bottom', fontsize=9)
    else:
        ax1.text(0.5, 0.5, 'No year data available', 
                ha='center', va='center', transform=ax1.transAxes)
        ax1.set_title('Publications by Year', fontweight='bold')
    
    # 2. Top journals
    ax2 = axes[0, 1]
    if journal_counts is not None and len(journal_counts) > 0:
        journals = journal_counts.index.tolist()
        counts = journal_counts.values
        
        # Truncate long journal names
        truncated_journals = [j[:30] + '...' if len(j) > 30 else j for j in journals]
        
        bars = ax2.barh(range(len(journals)), counts, color='lightcoral', edgecolor='black')
        ax2.set_xlabel('Number of Papers')
        ax2.set_title(f'Top {len(journals)} Journals', fontweight='bold')
        ax2.set_yticks(range(len(journals)))
        ax2.set_yticklabels(truncated_journals)
        ax2.invert_yaxis()  # Highest at top
        
        # Add value labels
        for i, (bar, count) in enumerate(zip(bars, counts)):
            width = bar.get_width()
            ax2.text(width + max(counts)*0.01, bar.get_y() + bar.get_height()/2.,
                    f'{count}', ha='left', va='center', fontsize=9)
    else:
        ax2.text(0.5, 0.5, 'No journal data available', 
                ha='center', va='center', transform=ax2.transAxes)
        ax2.set_title('Top Journals', fontweight='bold')
    
    # 3. Word cloud
    ax3 = axes[1, 0]
    if word_counts is not None and len(word_counts) > 0:
        # Generate word cloud
        wordcloud = WordCloud(
            width=800, 
            height=400, 
            background_color='white',
            max_words=100,
            contour_width=1,
            contour_color='steelblue'
        ).generate_from_frequencies(word_counts)
        
        ax3.imshow(wordcloud, interpolation='bilinear')
        ax3.axis('off')
        ax3.set_title('Word Cloud of Paper Titles', fontweight='bold')
    else:
        ax3.text(0.5, 0.5, 'No word frequency data available', 
                ha='center', va='center', transform=ax3.transAxes)
        ax3.set_title('Word Cloud', fontweight='bold')
    
    # 4. Abstract length distribution
    ax4 = axes[1, 1]
    if 'abstract_word_count' in df.columns:
        # Filter extreme values for better visualization
        abstract_lengths = df['abstract_word_count']
        filtered_lengths = abstract_lengths[abstract_lengths <= abstract_lengths.quantile(0.95)]
        
        ax4.hist(filtered_lengths, bins=30, color='lightgreen', edgecolor='black', alpha=0.7)
        ax4.set_xlabel('Abstract Length (words)')
        ax4.set_ylabel('Number of Papers')
        ax4.set_title('Distribution of Abstract Lengths', fontweight='bold')
        
        # Add statistics
        stats_text = f'Mean: {abstract_lengths.mean():.0f} words\n'
        stats_text += f'Median: {abstract_lengths.median():.0f} words\n'
        stats_text += f'Max: {abstract_lengths.max():.0f} words'
        ax4.text(0.95, 0.95, stats_text,
                transform=ax4.transAxes,
                verticalalignment='top',
                horizontalalignment='right',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    else:
        ax4.text(0.5, 0.5, 'No abstract length data available', 
                ha='center', va='center', transform=ax4.transAxes)
        ax4.set_title('Abstract Length Distribution', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('cord19_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("Visualizations saved as 'cord19_analysis.png'")

def save_analysis_results(df, year_counts, journal_counts, word_counts):
    """Save analysis results to files"""
    
    print("\n" + "="*50)
    print("SAVING ANALYSIS RESULTS")
    print("="*50)
    
    # Save cleaned data
    df.to_csv('cord19_cleaned.csv', index=False)
    print("✓ Cleaned data saved to 'cord19_cleaned.csv'")
    
    # Save year counts
    if year_counts is not None:
        year_df = pd.DataFrame({
            'year': year_counts.index,
            'paper_count': year_counts.values
        })
        year_df.to_csv('publications_by_year.csv', index=False)
        print("✓ Yearly publication counts saved to 'publications_by_year.csv'")
    
    # Save journal counts
    if journal_counts is not None:
        journal_df = pd.DataFrame({
            'journal': journal_counts.index,
            'paper_count': journal_counts.values
        })
        journal_df.to_csv('top_journals.csv', index=False)
        print("✓ Journal counts saved to 'top_journals.csv'")
    
    # Save word frequencies
    if word_counts is not None:
        word_df = pd.DataFrame({
            'word': list(word_counts.keys()),
            'frequency': list(word_counts.values())
        }).sort_values('frequency', ascending=False)
        word_df.to_csv('word_frequencies.csv', index=False)
        print("✓ Word frequencies saved to 'word_frequencies.csv'")
    
    # Create a summary report
    with open('analysis_summary.txt', 'w') as f:
        f.write("CORD-19 COVID-19 Research Analysis Summary\n")
        f.write("="*50 + "\n\n")
        
        f.write(f"Total Papers Analyzed: {len(df)}\n\n")
        
        if year_counts is not None:
            f.write("Publications by Year:\n")
            for year, count in year_counts.items():
                f.write(f"  {int(year)}: {count} papers\n")
            f.write("\n")
        
        if journal_counts is not None:
            f.write("Top 10 Journals:\n")
            for journal, count in journal_counts.head(10).items():
                percentage = (count / len(df)) * 100
                f.write(f"  {journal}: {count} papers ({percentage:.1f}%)\n")
            f.write("\n")
        
        if 'abstract_word_count' in df.columns:
            f.write("Abstract Statistics:\n")
            f.write(f"  Mean length: {df['abstract_word_count'].mean():.1f} words\n")
            f.write(f"  Median length: {df['abstract_word_count'].median():.1f} words\n")
            f.write(f"  Total words: {df['abstract_word_count'].sum():,} words\n")
        
    print("✓ Analysis summary saved to 'analysis_summary.txt'")