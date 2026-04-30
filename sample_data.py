import pandas as pd

def load_and_describe_data(filepath):
    # Load the CSV file into a DataFrame
    data = pd.read_csv(filepath)
    
    # Print the first 5 rows
    print("First 5 rows of the dataset:")
    print(data.head())
    
    # Print the number of missing values in each column
    print("\nNumber of missing values in each column:")
    print(data.isnull().sum())

if __name__ == "__main__":
    # File path to the health data CSV
    filepath = 'data/health_data.csv'
    load_and_describe_data(filepath)
