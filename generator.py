import pandas as pd
import numpy as np
import random

# Base data pools to randomly pick from
first_names = ['Amit', 'Riya', 'Rajesh', 'Priya', 'Sunil', 'Alok', 'Kavita', 'Pankaj', 'Deepika', 'Ramesh', 'Meera', 'Sameer', 'Swati', 'Vinod', 'Anjali', 'Manish', 'Arjun', 'Neha', 'Rohit', 'Suresh', 'Sneha', 'Gopal', 'Preeti', 'Aditya', 'Kiran', 'Mohan']
last_names = ['Sharma', 'Gupta', 'Verma', 'Singh', 'Kumar', 'Mehta', 'Yadav', 'Mishra', 'Reddy', 'Patil', 'Nair', 'Desai', 'Joshi', 'Iyer', 'Saxena', 'Khanna', 'Pandey', 'Kapoor', 'Bansal', 'Choudhary', 'Tiwari', 'Das']
cities = ['Delhi', 'Mumbai', 'Bangalore', 'Kolkata', 'Chennai', 'Hyderabad', 'Pune', 'Jaipur', 'Kochi']
departments = ['IT', 'HR', 'Finance', 'Sales', 'Operations', 'Marketing', 'Management']

# Set the number of rows you want in your large dataset
num_rows = 500
data = []

print(f"Generating {num_rows} rows of messy data...")

for i in range(num_rows):
    emp_id = 101 + i
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    age = random.randint(22, 60)
    
    # Generate reasonable base values
    salary = float(random.randint(30, 300) * 10000)
    experience = float(max(0, age - random.randint(20, 24)))
    city = random.choice(cities)
    dept = random.choice(departments)
    rating = round(random.uniform(3.0, 5.0), 1)

    # --- Inject Deliberate Errors ---
    
    # Salary errors (15% chance of some error occurring)
    sal_roll = random.random()
    if sal_roll < 0.05:
        salary = np.nan       # 5% chance of missing salary
    elif sal_roll < 0.10:
        salary = np.inf       # 5% chance of infinite salary
    elif sal_roll < 0.15:
        salary = -salary      # 5% chance of negative salary
        
    # Experience errors
    if random.random() < 0.05:
        experience = np.inf   # 5% chance of infinite experience
        
    # Rating errors
    if random.random() < 0.10:
        rating = np.nan       # 10% chance of missing rating

    # Append the row to our data list
    data.append([emp_id, name, age, salary, experience, city, dept, rating])

# Convert the list into a Pandas DataFrame
columns = ['Emp_ID', 'Name', 'Age', 'Salary (INR)', 'Experience (Years)', 'City', 'Department', 'Performance Rating']
df_large = pd.DataFrame(data, columns=columns)

# Save it to a new Excel file
output_file = 'test_data.xlsx'
df_large.to_excel(output_file, index=False)

print(f"Success! Your new dataset is saved as '{output_file}'.")