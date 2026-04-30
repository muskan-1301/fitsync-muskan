import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Constants
days = 365
start_date = datetime(2025, 1, 1)

# Generate dates
dates = [start_date + timedelta(days=i) for i in range(days)]

# Seed for reproducibility
np.random.seed(42)

# Generate realistic data
steps = np.random.normal(loc=8500, scale=3000, size=days).astype(int)
steps = np.clip(steps, 3000, 18000)

sleep_hours = np.random.normal(loc=7.2, scale=1.5, size=days)
sleep_hours = np.clip(sleep_hours, 4.5, 9.5)

heart_rate_bpm = np.random.normal(loc=68, scale=10, size=days).astype(int)
heart_rate_bpm = np.clip(heart_rate_bpm, 48, 110)

calories_burned = np.random.randint(1800, 4200, size=days)

active_minutes = np.random.randint(20, 180, size=days)

# Create DataFrame
fitness_data = pd.DataFrame({
    'Date': dates,
    'Steps': steps,
    'Sleep_Hours': sleep_hours,
    'Heart_Rate_bpm': heart_rate_bpm,
    'Calories_Burned': calories_burned,
    'Active_Minutes': active_minutes
})

# Introduce 5 random NaN values
for _ in range(5):
    idx = np.random.choice(fitness_data.index)
    col = np.random.choice(fitness_data.columns[1:])  # Skip 'Date'
    fitness_data.at[idx, col] = np.nan

# Save to CSV file
fitness_data.to_csv('data/health_data.csv', index=False)
print("Data generated and saved to 'data/health_data.csv'")