# app.py
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import re
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #3B82F6;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    .stButton>button {
        background-color: #3B82F6;
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 0.5rem 2rem;
    }
    .info-box {
        background-color: #F0F9FF;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #3B82F6;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and cache the data"""
    try:
        df = pd.read_csv('cord19_cleaned.csv')
        return df
    except FileNotFoundError:
        st.error("Cleaned data file not found. Please run the analysis script first.")
        return None

@st.cache_data
def load_summary_data():
    """Load summary data"""
    try:
        year_df = pd.read_csv('publications_by_year.csv')
        journal_df = pd.read_csv('top_journals.csv')
        return year_df, journal_df
    except:
        return None, None

def create_wordcloud(df, column='title'):
    """Create a word cloud from text column"""
    if column not in df.columns:
        return None
    
    # Combine all text
    all_text = ' '.join(df[column].dropna().astype(str))
    
    # Generate word cloud
    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white',
        max_words=100,
        contour_width=1,
        contour_color='steelblue'
    ).generate(all_text)
    
    return wordcloud

def main():
    # Header
    st.markdown('<h1 class="main-header">📊 CORD-19 COVID-19 Research Explorer</h1>', unsafe_allow_html=True)
    
    # Introduction
    st.markdown("""
    <div class="info-box">
    <h3>About This Dashboard</h3>
    <p>This interactive dashboard explores the CORD-19 dataset, a comprehensive collection 
    of COVID-19 research papers. Analyze publication trends, explore top journals, 
    and discover common themes in pandemic research.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    with st.spinner('Loading data...'):
        df = load_data()
    
    if df is None:
        st.warning("Please run the analysis script first to generate the cleaned data.")
        return
    
    # Sidebar
    st.sidebar.title("🔧 Controls & Filters")
    st.sidebar.markdown("---")
    
    # Year filter
    if 'publication_year' in df.columns:
        min_year = int(df['publication_year'].min())
        max_year = int(df['publication_year'].max())
        
        st.sidebar.subheader("Publication Year Range")
        year_range = st.sidebar.slider(
            "Select years:",
            min_value=min_year,
            max_value=max_year,
            value=(min_year, max_year),
            step=1
        )
        
        # Filter data based on year range
        filtered_df = df[
            (df['publication_year'] >= year_range[0]) & 
            (df['publication_year'] <= year_range[1])
        ]
    else:
        filtered_df = df
        year_range = (2019, 2022)
    
    # Journal filter
    if 'journal' in df.columns:
        st.sidebar.subheader("Journal Selection")
        all_journals = ['All'] + sorted(df['journal'].unique().tolist())
        selected_journals = st.sidebar.multiselect(
            "Select journals:",
            options=all_journals,
            default=['All']
        )
        
        if 'All' not in selected_journals and selected_journals:
            filtered_df = filtered_df[filtered_df['journal'].isin(selected_journals)]
    
    # Abstract length filter
    if 'abstract_word_count' in df.columns:
        st.sidebar.subheader("Abstract Length")
        min_length = int(df['abstract_word_count'].min())
        max_length = int(df['abstract_word_count'].max())
        
        length_range = st.sidebar.slider(
            "Abstract word count:",
            min_value=min_length,
            max_value=max_length,
            value=(0, max_length),
            step=10
        )
        
        filtered_df = filtered_df[
            (filtered_df['abstract_word_count'] >= length_range[0]) & 
            (filtered_df['abstract_word_count'] <= length_range[1])
        ]
    
    st.sidebar.markdown("---")
    st.sidebar.info(f"Showing **{len(filtered_df):,}** papers")
    
    # Main content
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Overview", 
        "📅 Timeline", 
        "🏢 Journals", 
        "📖 Content Analysis",
        "🔍 Paper Browser"
    ])
    
    with tab1:
        st.markdown('<h2 class="sub-header">Dataset Overview</h2>', unsafe_allow_html=True)
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Papers", f"{len(filtered_df):,}")
        
        with col2:
            if 'publication_year' in filtered_df.columns:
                unique_years = filtered_df['publication_year'].nunique()
                st.metric("Years Covered", unique_years)
            else:
                st.metric("Years Covered", "N/A")
        
        with col3:
            if 'journal' in filtered_df.columns:
                unique_journals = filtered_df['journal'].nunique()
                st.metric("Unique Journals", unique_journals)
            else:
                st.metric("Unique Journals", "N/A")
        
        with col4:
            if 'abstract_word_count' in filtered_df.columns:
                avg_length = filtered_df['abstract_word_count'].mean()
                st.metric("Avg Abstract Length", f"{avg_length:.0f} words")
            else:
                st.metric("Avg Abstract Length", "N/A")
        
        # Data preview
        st.markdown('<h3 class="sub-header">Data Preview</h3>', unsafe_allow_html=True)
        st.dataframe(
            filtered_df[['title', 'journal', 'publication_year', 'abstract_word_count']].head(10),
            use_container_width=True
        )
    
    with tab2:
        st.markdown('<h2 class="sub-header">Publication Timeline</h2>', unsafe_allow_html=True)
        
        if 'publication_year' in filtered_df.columns:
            # Yearly publications
            yearly_counts = filtered_df['publication_year'].value_counts().sort_index()
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Line chart
                fig = px.line(
                    x=yearly_counts.index,
                    y=yearly_counts.values,
                    markers=True,
                    title="Publications by Year",
                    labels={'x': 'Year', 'y': 'Number of Papers'}
                )
                fig.update_traces(line_color='#3B82F6', line_width=3)
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Bar chart
                fig = px.bar(
                    x=yearly_counts.index,
                    y=yearly_counts.values,
                    title="Yearly Counts",
                    labels={'x': 'Year', 'y': 'Papers'}
                )
                fig.update_traces(marker_color='#10B981')
                st.plotly_chart(fig, use_container_width=True)
            
            # Monthly breakdown if available
            if 'publication_month' in filtered_df.columns:
                st.markdown('<h3 class="sub-header">Monthly Distribution</h3>', unsafe_allow_html=True)
                
                # Create month-year column
                filtered_df['month_year'] = pd.to_datetime(
                    filtered_df[['publication_year', 'publication_month']].assign(day=1)
                ).dt.to_period('M')
                
                monthly_counts = filtered_df['month_year'].astype(str).value_counts().sort_index()
                
                fig = px.area(
                    x=monthly_counts.index,
                    y=monthly_counts.values,
                    title="Monthly Publication Trend",
                    labels={'x': 'Month', 'y': 'Papers'}
                )
                fig.update_traces(fillcolor='rgba(59, 130, 246, 0.3)')
                st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.markdown('<h2 class="sub-header">Journal Analysis</h2>', unsafe_allow_html=True)
        
        if 'journal' in filtered_df.columns:
            # Top journals
            top_journals = filtered_df['journal'].value_counts().head(15)
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Horizontal bar chart
                fig = px.bar(
                    x=top_journals.values,
                    y=top_journals.index,
                    orientation='h',
                    title="Top Publishing Journals",
                    labels={'x': 'Number of Papers', 'y': 'Journal'}
                )
                fig.update_traces(marker_color='#8B5CF6')
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Pie chart
                fig = px.pie(
                    values=top_journals.values,
                    names=top_journals.index,
                    title="Journal Distribution",
                    hole=0.4
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Journal statistics
            st.markdown('<h3 class="sub-header">Journal Statistics</h3>', unsafe_allow_html=True)
            
            journal_stats = filtered_df['journal'].value_counts().describe()
            stats_df = pd.DataFrame({
                'Statistic': journal_stats.index,
                'Value': journal_stats.values
            })
            st.dataframe(stats_df, use_container_width=True)
    
    with tab4:
        st.markdown('<h2 class="sub-header">Content Analysis</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Word cloud
            st.markdown('<h3 class="sub-header">Title Word Cloud</h3>', unsafe_allow_html=True)
            
            wordcloud = create_wordcloud(filtered_df, 'title')
            if wordcloud:
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.imshow(wordcloud, interpolation='bilinear')
                ax.axis('off')
                st.pyplot(fig)
            else:
                st.warning("Could not generate word cloud")
        
        with col2:
            # Abstract length distribution
            st.markdown('<h3 class="sub-header">Abstract Length Distribution</h3>', unsafe_allow_html=True)
            
            if 'abstract_word_count' in filtered_df.columns:
                fig = px.histogram(
                    filtered_df,
                    x='abstract_word_count',
                    nbins=30,
                    title="Abstract Word Count Distribution",
                    labels={'abstract_word_count': 'Word Count'}
                )
                fig.update_traces(marker_color='#F59E0B')
                st.plotly_chart(fig, use_container_width=True)
        
        # Common words
        st.markdown('<h3 class="sub-header">Most Common Words in Titles</h3>', unsafe_allow_html=True)
        
        if 'title' in filtered_df.columns:
            # Extract words
            all_titles = ' '.join(filtered_df['title'].dropna().astype(str))
            words = re.findall(r'\b[a-zA-Z]{4,}\b', all_titles.lower())
            
            # Remove stopwords
            stopwords = set(['with', 'from', 'this', 'that', 'were', 'have', 'been', 'they', 'their'])
            filtered_words = [w for w in words if w not in stopwords]
            
            # Count frequencies
            word_counts = Counter(filtered_words).most_common(20)
            
            # Create dataframe
            word_df = pd.DataFrame(word_counts, columns=['Word', 'Frequency'])
            
            # Display as table and chart
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.dataframe(word_df, use_container_width=True)
            
            with col2:
                fig = px.bar(
                    word_df,
                    x='Frequency',
                    y='Word',
                    orientation='h',
                    title="Top 20 Words",
                    color='Frequency',
                    color_continuous_scale='Viridis'
                )
                st.plotly_chart(fig, use_container_width=True)
    
    with tab5:
        st.markdown('<h2 class="sub-header">Paper Browser</h2>', unsafe_allow_html=True)
        
        # Search functionality
        search_term = st.text_input("🔍 Search papers by title or abstract:", "")
        
        if search_term:
            search_results = filtered_df[
                filtered_df['title'].str.contains(search_term, case=False, na=False) |
                filtered_df['abstract'].str.contains(search_term, case=False, na=False)
            ]
        else:
            search_results = filtered_df
        
        # Display results
        st.write(f"Found **{len(search_results)}** papers")
        
        for idx, row in search_results.head(20).iterrows():
            with st.expander(f"📄 {row.get('title', 'No title')[:100]}..."):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.write(f"**Title:** {row.get('title', 'N/A')}")
                    if pd.notna(row.get('abstract')):
                        st.write(f"**Abstract:** {row.get('abstract', '')[:500]}...")
                
                with col2:
                    st.write(f"**Journal:** {row.get('journal', 'N/A')}")
                    if pd.notna(row.get('publication_year')):
                        st.write(f"**Year:** {int(row.get('publication_year'))}")
                    if pd.notna(row.get('abstract_word_count')):
                        st.write(f"**Words:** {int(row.get('abstract_word_count'))}")
        
        # Download option
        if len(search_results) > 0:
            csv = search_results[['title', 'journal', 'publication_year', 'abstract']].to_csv(index=False)
            st.download_button(
                label="📥 Download Search Results (CSV)",
                data=csv,
                file_name="cord19_search_results.csv",
                mime="text/csv"
            )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #6B7280;">
    <p>CORD-19 COVID-19 Research Explorer | Created with Streamlit</p>
    <p>Data Source: <a href="https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge">CORD-19 Dataset</a></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()