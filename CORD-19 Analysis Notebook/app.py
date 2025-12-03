
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import numpy as np

# Page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 CORD-19 COVID-19 Research Explorer")
st.write("Explore COVID-19 research papers from the CORD-19 dataset")

# Load data
@st.cache_data
def load_clean_data():
    try:
        df = pd.read_csv('cord19_cleaned.csv')
        return df
    except:
        st.error("Please run the analysis notebook first to generate cleaned data")
        return pd.DataFrame()

# Load the data
df = load_clean_data()

if not df.empty:
    # Sidebar filters
    st.sidebar.title("Filters")

    # Year filter
    if 'year' in df.columns:
        min_year = int(df['year'].min())
        max_year = int(df['year'].max())
        year_range = st.sidebar.slider(
            "Select Year Range",
            min_year, max_year, (min_year, max_year)
        )

        # Filter data
        filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
    else:
        filtered_df = df

    # Journal filter
    if 'journal' in df.columns:
        journals = ['All'] + sorted(df['journal'].unique().tolist())[:20]
        selected_journal = st.sidebar.selectbox("Select Journal", journals)

        if selected_journal != 'All':
            filtered_df = filtered_df[filtered_df['journal'] == selected_journal]

    st.sidebar.info(f"Showing {len(filtered_df):,} papers")

    # Main content - Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Visualizations", "Data", "Search"])

    with tab1:
        st.header("Dataset Overview")

        # Metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Papers", len(filtered_df))
        with col2:
            if 'year' in filtered_df.columns:
                st.metric("Years", filtered_df['year'].nunique())
        with col3:
            if 'journal' in filtered_df.columns:
                st.metric("Journals", filtered_df['journal'].nunique())
        with col4:
            if 'abstract_word_count' in filtered_df.columns:
                st.metric("Avg Abstract", f"{filtered_df['abstract_word_count'].mean():.0f} words")

        # Data preview
        st.subheader("Data Preview")
        st.dataframe(filtered_df[['title', 'journal', 'year', 'abstract_word_count']].head(10))

    with tab2:
        st.header("Visualizations")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Publications by Year")
            if 'year' in filtered_df.columns:
                year_counts = filtered_df['year'].value_counts().sort_index()
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.bar(year_counts.index.astype(str), year_counts.values, color='skyblue')
                ax.set_xlabel('Year')
                ax.set_ylabel('Number of Papers')
                ax.grid(True, alpha=0.3)
                st.pyplot(fig)

        with col2:
            st.subheader("Top Journals")
            if 'journal' in filtered_df.columns:
                journal_counts = filtered_df['journal'].value_counts().head(10)
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.barh(range(len(journal_counts)), journal_counts.values)
                ax.set_yticks(range(len(journal_counts)))
                ax.set_yticklabels(journal_counts.index)
                ax.invert_yaxis()
                ax.set_xlabel('Number of Papers')
                st.pyplot(fig)

        # Word cloud
        st.subheader("Word Cloud of Titles")
        if 'title' in filtered_df.columns:
            all_titles = ' '.join(filtered_df['title'].dropna().astype(str))
            wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            st.pyplot(fig)

    with tab3:
        st.header("Data Details")

        # Show filtered data
        st.subheader("Filtered Data")
        st.dataframe(filtered_df)

        # Download button
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data (CSV)",
            data=csv,
            file_name="cord19_filtered.csv",
            mime="text/csv"
        )

    with tab4:
        st.header("Search Papers")

        # Search box
        search_term = st.text_input("Search in titles:")

        if search_term:
            results = filtered_df[filtered_df['title'].str.contains(search_term, case=False, na=False)]
            st.write(f"Found {len(results)} papers")

            for idx, row in results.head(20).iterrows():
                with st.expander(f"📄 {row['title'][:80]}..."):
                    st.write(f"**Journal:** {row.get('journal', 'N/A')}")
                    if 'year' in row:
                        st.write(f"**Year:** {row['year']}")
                    if 'abstract' in row and pd.notna(row['abstract']):
                        st.write(f"**Abstract:** {row['abstract'][:500]}...")
        else:
            st.info("Enter a search term to find papers")

    # Footer
    st.markdown("---")
    st.markdown("**CORD-19 Data Explorer** | Created with Streamlit | Data from Kaggle CORD-19 Dataset")

else:
    st.warning("No data available. Please run the analysis notebook first.")

print("Run the app with: streamlit run app.py")
