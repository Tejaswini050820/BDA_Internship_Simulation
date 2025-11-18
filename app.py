import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st
import matplotlib.pyplot as plt
from collections import Counter
import re

# --- 1. CONFIGURATION AND DATA LOADING ---
DATA_FILE = 'internship_data.csv'

# Set Streamlit Page Config (optional, but good practice)
st.set_page_config(layout="wide", page_title="BDA Internship Placement Simulation")

@st.cache_data
def load_data(file_path):
    """Loads and preprocesses the internship data."""
    df = pd.read_csv(file_path)
    
    # Ensure Stipend is handled as integer for Placed students, 0 for Not Placed
    df['Stipend'] = df['Stipend'].fillna(0).astype(int)
    
    # Standardize Major column for clean visualization
    df['Major'] = df['Major'].str.replace(' Engineering \(.*?\)', '', regex=True)
    return df

df = load_data(DATA_FILE)

# --- 2. CORE BDA ANALYSIS FUNCTIONS ---

def calculate_placement_metrics(df_subset):
    """Calculates key placement metrics for a given data subset."""
    total_students = len(df_subset)
    placed_students = df_subset[df_subset['Placement_Status'] == 'Placed']
    
    placement_rate = (len(placed_students) / total_students * 100) if total_students > 0 else 0
    avg_stipend = placed_students['Stipend'].mean() if len(placed_students) > 0 else 0
    
    return placement_rate, avg_stipend, total_students

def skill_correlation_analysis(df_placed):
    """Analyzes the frequency of skills among placed students."""
    # Combine all skill tags into a single list
    all_skills = []
    for tags in df_placed['Skill_Tags'].dropna():
        # Split by comma and strip whitespace
        skills = [re.sub(r'[^a-zA-Z0-9\s]', '', s).strip() for s in tags.split(',')]
        all_skills.extend(skills)
        
    # Count the frequency of each skill
    skill_counts = Counter(all_skills)
    skill_df = pd.DataFrame(skill_counts.items(), columns=['Skill', 'Count']).sort_values(by='Count', ascending=False)
    
    return skill_df.head(10)

# --- 3. VISUALIZATION FUNCTIONS ---

def plot_placement_by_major(df_subset):
    """Creates a bar chart of placement rate by Major."""
    major_summary = df_subset.groupby('Major')['Placement_Status'].value_counts(normalize=True).mul(100).rename('Rate').reset_index()
    
    # Filter for the 'Placed' rate
    placed_rates = major_summary[major_summary['Placement_Status'] == 'Placed'].sort_values(by='Rate', ascending=False)
    
    fig = px.bar(
        placed_rates, 
        x='Major', 
        y='Rate', 
        color='Major',
        title='Placement Rate (%) by Major',
        text_auto='.2s',
        labels={'Rate': 'Placement Rate (%)'},
        template='plotly_white'
    )
    fig.update_traces(textposition='outside')
    fig.update_layout(showlegend=False)
    return fig

def plot_top_companies(df_placed):
    """Creates a bar chart of top companies by placement count."""
    top_companies = df_placed['Company_Name'].value_counts().reset_index().head(10)
    top_companies.columns = ['Company_Name', 'Placements']
    
    fig = px.bar(
        top_companies, 
        x='Placements', 
        y='Company_Name', 
        orientation='h',
        color='Company_Name',
        title='Top 10 Companies by Number of Placements',
        labels={'Company_Name': 'Company'},
        template='plotly_white'
    )
    fig.update_layout(yaxis={'categoryorder': 'total ascending'}, showlegend=False)
    return fig

def plot_stipend_vs_gpa(df_placed):
    """Creates a scatter plot showing Stipend vs. GPA colored by Major."""
    fig = px.scatter(
        df_placed, 
        x='GPA', 
        y='Stipend', 
        color='Major',
        hover_data=['Name', 'Company_Name'],
        title='Stipend vs. GPA (Colored by Major)',
        labels={'Stipend': 'Stipend (INR)', 'GPA': 'GPA (out of 10)'},
        template='plotly_white'
    )
    return fig


# --- 4. STREAMLIT APP LAYOUT (The Simulation) ---

st.title("🎓 Big Data Analysis: Internship Placement Simulation")
st.markdown("---")

# Sidebar for Filtering (The 'Simulation' of Live Querying)
st.sidebar.header("Data Filters (Simulated Live Query)")

selected_year = st.sidebar.selectbox('Select Academic Year:', options=['All Years'] + sorted(df['Year'].unique().tolist()))
selected_major = st.sidebar.multiselect('Filter by Major:', options=sorted(df['Major'].unique().tolist()), default=sorted(df['Major'].unique().tolist()))

# Apply filters
filtered_df = df[df['Major'].isin(selected_major)]
if selected_year != 'All Years':
    filtered_df = filtered_df[filtered_df['Year'] == selected_year]

# Calculate metrics on the filtered data
placement_rate, avg_stipend, total_students = calculate_placement_metrics(filtered_df)
placed_df = filtered_df[filtered_df['Placement_Status'] == 'Placed']

# --- KPI Section ---
col1, col2, col3 = st.columns(3)
col1.metric("Total Students Analyzed", f"{total_students:,}")
col2.metric("Overall Placement Rate", f"{placement_rate:.2f}%")
col3.metric("Average Stipend Offered", f"₹ {int(avg_stipend):,}")

st.markdown("---")

# --- Chart Section (Analysis Deep Dive) ---
st.header("Detailed BDA Insights")

# Row 1: Placement by Major & Top Companies
col4, col5 = st.columns(2)
with col4:
    if not filtered_df.empty:
        st.plotly_chart(plot_placement_by_major(filtered_df), use_container_width=True)
    else:
        st.info("No data available for the selected filters.")

with col5:
    if not placed_df.empty:
        st.plotly_chart(plot_top_companies(placed_df), use_container_width=True)
    else:
        st.info("No placement data available for the selected filters.")
        
st.markdown("---")

# Row 2: Stipend vs GPA & Top Skills
col6, col7 = st.columns(2)
with col6:
    if not placed_df.empty:
        st.plotly_chart(plot_stipend_vs_gpa(placed_df), use_container_width=True)
    else:
        st.info("No placement data available for Stipend vs GPA analysis.")

with col7:
    st.subheader("Top Skills Correlated with Placement")
    if not placed_df.empty:
        skill_df = skill_correlation_analysis(placed_df)
        st.dataframe(skill_df, use_container_width=True, hide_index=True)
    else:
        st.info("No placement data for skill analysis.")