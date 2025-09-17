import pandas as pd
from data_loader import load_and_prepare_data

def analyze_team_performance(df):
    """
    Analyzes the performance of each team based on the provided match data.
    """
    # Get a list of all teams
    teams = pd.concat([df['HomeTeam'], df['AwayTeam']]).unique()

    # Create a dictionary to store team stats
    team_stats = {}

    for team in teams:
        # Filter for home and away games
        home_games = df[df['HomeTeam'] == team]
        away_games = df[df['AwayTeam'] == team]

        # Calculate stats
        goals_scored = home_games['FTHG'].sum() + away_games['FTAG'].sum()
        goals_conceded = home_games['FTAG'].sum() + away_games['FTHG'].sum()
        shots_for = home_games['HS'].sum() + away_games['AS'].sum()
        shots_against = home_games['AS'].sum() + away_games['HS'].sum()
        yellow_cards = home_games['HY'].sum() + away_games['AY'].sum()
        red_cards = home_games['HR'].sum() + away_games['AR'].sum()

        # Store stats
        team_stats[team] = {
            'Goals Scored': goals_scored,
            'Goals Conceded': goals_conceded,
            'Shots For': shots_for,
            'Shots Against': shots_against,
            'Yellow Cards': yellow_cards,
            'Red Cards': red_cards
        }

    # Convert the dictionary to a DataFrame
    stats_df = pd.DataFrame.from_dict(team_stats, orient='index')

    # Calculate per-game averages
    stats_df['Avg Shots For'] = stats_df['Shots For'] / (df.groupby('HomeTeam').size() + df.groupby('AwayTeam').size())
    stats_df['Avg Shots Against'] = stats_df['Shots Against'] / (df.groupby('HomeTeam').size() + df.groupby('AwayTeam').size())

    return stats_df

import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze team performance.")
    parser.add_argument("filepath", help="Path to the data file", default="data/season-2324.csv", nargs='?')
    args = parser.parse_args()

    # Load the data
    soccer_data = load_and_prepare_data(args.filepath)

    # Analyze team performance
    team_performance_summary = analyze_team_performance(soccer_data)

    # Print the summary
    print("\nTeam Performance Summary:")
    print(team_performance_summary)
