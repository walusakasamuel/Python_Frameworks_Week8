# CORD-19 COVID-19 Research Analysis

A comprehensive analysis of the CORD-19 dataset with an interactive Streamlit dashboard.

## Python Frameworks 

## 📋 Project Overview

This project analyzes the CORD-19 metadata to uncover insights about COVID-19 research publications, including publication trends, top journals, and common research themes.

## 🎯 Learning Objectives

- Practice loading and exploring large datasets
- Learn data cleaning and preprocessing techniques
- Create meaningful visualizations
- Build interactive web applications with Streamlit
- Present data insights effectively

## 📁 Project Structure
### Files Included
1. `CORD19_Analysis_Final.ipynb` - Complete analysis notebook
2. `app.py` - Streamlit web application
3. `cord19_cleaned.csv` - Cleaned dataset
4. `top_journals.csv` - Journal statistics
5. Visualizations (.png files):
   - publications_by_year.png
   - top_journals.png
   - word_cloud.png
   - abstract_lengths.png
6. `analysis_report.txt` - Summary report


## 🚀 Quick Start

### 1. Installation
Option 1: Using Jupyter Notebook (Recommended)

# 1. Clone the repository
git clone <https://github.com/walusakasamuel/Python_Frameworks_Week8.git>
cd Python_Frameworks_Week8
# 2. Install dependencies
pip install pandas matplotlib seaborn streamlit wordcloud
# 3. Open the notebook
jupyter notebook CORD19_Analysis_Final.ipynb
# 4. Run all cells (Kernel → Restart & Run All)
# 5. Run the Streamlit app
streamlit run app.py

Option 2: Using Python Scripts
# If you prefer scripts instead of notebook:
python -c "
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
# The analysis code here
print('Analysis complete!')
"

# Install dependencies
pip install -r requirements.txt


📊 Analysis Details
2. Download Data
Download metadata.csv from Kaggle CORD-19 Dataset and place it in the project root directory.

3. Run Analysis
bash
# Run the complete analysis pipeline
python main.py

4. Launch Streamlit App
bash
# Start the interactive dashboard
streamlit run app.py
Then open your browser and go to http://localhost:8501

📊 Features
Data Analysis
Load and explore CORD-19 metadata
Clean and preprocess data
Analyze publication trends over time
Identify top publishing journals
Word frequency analysis and word clouds
Interactive Dashboard
Filter data by year range and journal
Visualize publication trends
Explore journal distributions
Search and browse individual papers
Download filtered results

📈 Key Insights
Based on the analysis, you'll discover:
Publication patterns during the pandemic
Most active journals in COVID-19 research
Common themes and keywords in research papers
Abstract length distributions
Temporal trends in research focus

🛠️ Technologies Used
Python 3.8+
Pandas: Data manipulation and analysis
Matplotlib/Seaborn: Static visualizations
Plotly: Interactive visualizations
Streamlit: Web application framework
WordCloud: Text visualization

📝 Assignment Tasks Completed
Part 1: Data Loading and Basic Exploration ✓
Load metadata.csv into pandas DataFrame
Examine data structure and dimensions
Check data types and missing values
Generate basic statistics

Part 2: Data Cleaning and Preparation ✓
Handle missing values in important columns
Convert dates to datetime format
Extract year/month for time-based analysis
Create new columns (abstract word count, etc.)
Filter for COVID-19 relevant papers

Part 3: Data Analysis and Visualization ✓
Analyze publications by year
Identify top journals
Word frequency analysis
Create comprehensive visualizations
Generate word cloud

Part 4: Streamlit Application ✓
Interactive dashboard with filters
Multiple visualization types
Data preview and search functionality
Download capabilities

Part 5: Documentation and Reflection ✓
Comprehensive code comments
Generated analysis reports

This README documentation

🎓 Learning Outcomes
Through this project, you'll gain practical experience in:
Working with real-world research datasets
The complete data science workflow
Building interactive data applications
Effective data visualization
Professional code documentation

🤝 Contributing
Feel free to fork this project and submit pull requests with improvements!

📄 License
This project is created for educational purposes as part of a Python frameworks assignment.

👤 Author
Samuel Walusaka

🔗 GitHub Repository
https://github.com/walusakasamuel/Python_Frameworks_Week8.git