# 🎓 BDA Project: Internship Placement Database Simulation

This project simulates an Internship Placement Database and performs Big Data Analysis (BDA) using Python libraries like Pandas for data manipulation, and Streamlit/Plotly for live, interactive visualization.

The purpose of this project is to analyze placement trends across different academic years, majors, GPA scores, and skill sets.

---

## 📊 Key Features & Analysis

The Streamlit dashboard (`app.py`) provides the following interactive analysis:

1.  **Dynamic Filtering:** The simulation allows users to filter the entire dataset by **Academic Year** and **Major** to see real-time changes in metrics and charts.
2.  **Key Performance Indicators (KPIs):** Displays overall Placement Rate, Average Stipend, and Total Students analyzed based on current filters.
3.  **Placement Rate by Major:** Visualizes which majors have the highest placement success rates.
4.  **Top Company Analysis:** Identifies the top 10 companies hiring interns based on the dataset.
5.  **Stipend vs. GPA Correlation:** A scatter plot demonstrating the strong correlation between higher GPA and higher stipend offers, colored by Major (a key data insight).
6.  **Skill Correlation:** Analyzes the **Top 10 Skill Tags** that lead to successful placements.

---

## 🛠️ Technology Stack

* **Language:** Python 3
* **Data Handling & Analysis:** `Pandas` (used for big data-style operations)
* **Data Generation:** `Faker` (used in `generate_data.py` to create the 15,000-record dataset)
* **Visualization & Simulation:** `Streamlit` and `Plotly Express` (for the live working dashboard)

---

## 🚀 How to Run the Project

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/yourusername/BDA_Internship_Simulation.git](https://github.com/yourusername/BDA_Internship_Simulation.git)
    cd BDA_Internship_Simulation
    ```
2.  **Setup Virtual Environment and Install Dependencies:**
    ```bash
    python -m venv venv
    venv\Scripts\activate  # On Windows
    # source venv/bin/activate # On macOS/Linux
    pip install -r requirements.txt
    ```
3.  **Generate Data (If 'internship_data.csv' is missing):**
    ```bash
    python generate_data.py
    ```
4.  **Launch the Live Simulation Dashboard:**
    ```bash
    streamlit run app.py
    ```
    This will open the interactive dashboard in your default web browser.