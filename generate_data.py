import pandas as pd
import numpy as np
from faker import Faker
import random

# Initialize Faker
fake = Faker()

# Configuration
NUM_RECORDS = 15000
OUTPUT_FILE = 'internship_data.csv'

# Define Categories
MAJORS = ['Computer Science Engineering (CSE)', 'Information Technology (IT)', 'Electronics & Communication (ECE)', 'Mechanical Engineering (ME)']
CITIES = ['Bengaluru', 'Mumbai', 'Hyderabad', 'New Delhi', 'Pune']
COMPANIES = ['TCS', 'Infosys', 'Wipro', 'Google', 'Amazon', 'Accenture', 'Microsoft', 'Capgemini', 'IBM', 'Cognizant']
SKILL_TAGS = ['Python', 'SQL', 'Cloud Computing', 'Machine Learning', 'Data Analysis', 'Web Development', 'C++', 'Java']
YEARS = [2022, 2023, 2024]
PLACEMENT_STATUS = ['Placed', 'Not Placed']

# Function to generate a single record
def generate_placement_record(record_id):
    student_id = f"S{10000 + record_id}"
    name = fake.name()
    major = random.choice(MAJORS)
    city = random.choice(CITIES)
    company_name = random.choice(COMPANIES)
    year = random.choice(YEARS)
    
    # Generate GPA (more favorable for CSE/IT)
    if major in ['CSE', 'IT']:
        gpa = round(np.random.normal(loc=8.5, scale=0.7), 2)
    else:
        gpa = round(np.random.normal(loc=7.5, scale=1.0), 2)
    gpa = min(max(gpa, 5.0), 10.0) # Keep GPA between 5.0 and 10.0

    # Determine placement status based on GPA
    if gpa >= 8.0 and random.random() > 0.1: # High GPA, high chance of placement
        status = 'Placed'
    elif gpa >= 7.0 and random.random() > 0.4:
        status = 'Placed'
    else:
        status = random.choice(PLACEMENT_STATUS)
        
    # Generate stipend
    stipend = 0
    if status == 'Placed':
        base_stipend = random.choice([25000, 35000, 50000, 75000, 100000])
        # Add noise based on GPA
        stipend = base_stipend + int((gpa - 7.0) * 10000)
        stipend = max(10000, stipend)
    
    # Generate skill tags (2 to 4 random tags)
    num_skills = random.randint(2, 4)
    skill_tags = ', '.join(random.sample(SKILL_TAGS, num_skills))
    
    return [student_id, name, major, gpa, city, company_name, stipend, status, year, skill_tags]

# Main execution
print(f"Generating {NUM_RECORDS} records...")
data = [generate_placement_record(i) for i in range(NUM_RECORDS)]

# Create DataFrame
columns = ['Student_ID', 'Name', 'Major', 'GPA', 'City', 'Company_Name', 'Stipend', 'Placement_Status', 'Year', 'Skill_Tags']
df = pd.DataFrame(data, columns=columns)

# Save to CSV
df.to_csv(OUTPUT_FILE, index=False)
print(f"Data generation complete! Saved to {OUTPUT_FILE}. The file size is: {round(df.memory_usage(index=True).sum() / (1024 * 1024), 2)} MB.")
print("\n--- Sample Data ---")
print(df.head())