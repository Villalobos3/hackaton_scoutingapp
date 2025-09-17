import pandas as pd

def load_and_prepare_data(filepath):
    """
    Loads the soccer data from a CSV file, prepares it for analysis,
    and prints some basic information.
    """
    # Load the dataset
    df = pd.read_csv(filepath)

    # Display the first few rows of the dataframe
    print("First 5 rows of the dataset:")
    print(df.head())

    # Display a concise summary of the dataframe
    print("\nDataFrame Info:")
    df.info()

    # Convert 'Date' column to datetime objects
    df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%y')
    print("\n'Date' column converted to datetime.")

    # Check for missing values
    print("\nMissing values in each column:")
    print(df.isnull().sum())

    # Drop the 'Referee' column as it is empty
    if 'Referee' in df.columns:
        df = df.drop(columns=['Referee'])
        print("\n'Referee' column dropped.")

    return df

import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Load and prepare soccer data.")
    parser.add_argument("filepath", help="Path to the data file", default="data/season-2324.csv", nargs='?')
    args = parser.parse_args()

    # Load and prepare the data
    soccer_data = load_and_prepare_data(args.filepath)

    # You can add more processing steps here if needed
    print("\nData loading and initial processing complete.")
