import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from data_loader import load_and_prepare_data
from team_analyzer import analyze_team_performance

def analyze_team_styles(stats_df):
    """
    Analyzes team styles using clustering based on performance statistics.
    """
    # Select features for clustering
    features = stats_df[['Avg Shots For', 'Avg Shots Against', 'Goals Scored', 'Goals Conceded']]

    # Standardize the features
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    # Determine the optimal number of clusters (e.g., using the elbow method)
    # For simplicity, we'll use a fixed number of clusters (e.g., 4)
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(scaled_features)

    # Add the cluster labels to the DataFrame
    stats_df['Style Cluster'] = clusters

    return stats_df

import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze team styles using clustering.")
    parser.add_argument("filepath", help="Path to the data file", default="data/season-2324.csv", nargs='?')
    args = parser.parse_args()

    # Load and prepare the data
    soccer_data = load_and_prepare_data(args.filepath)

    # Get team performance summary
    team_summary = analyze_team_performance(soccer_data)

    # Analyze team styles
    styled_teams = analyze_team_styles(team_summary)

    # Print the results, sorted by cluster
    print("\nTeam Style Analysis:")
    print(styled_teams.sort_values('Style Cluster'))
