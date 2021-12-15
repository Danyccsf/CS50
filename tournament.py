# Simulate a sports tournament

import csv
import sys
import random

# Number of simluations to run
N = 1000


def main():

    # Ensure correct usage
    if len(sys.argv) != 2:
        sys.exit("Usage: python tournament.py FILENAME")

    teams = []
    # TODO: Read teams into memory from file
    # * Access to the CSV file's name using [] and store it in a variable filename
    filename = sys.argv[1]

    # * Open the filename and call it f
    with open(filename) as f:

        # * Read the file f one row (dictionary) at a time and call it reader
        reader = csv.DictReader(f)

        # * Loop over the data of reader.
        for team in reader:
            # * Access the value, turn it into integer and store it in the dictionary
            team["rating"] = int(team["rating"])
            # * Add the new team to the end of the list of teams
            teams.append(team)

    counts = {}
    # TODO: Simulate N tournaments and keep track of win counts
    # * Loop N times
    for i in range(N):

        # * Simulate a tournament with those teams and save the result in winner
        winner = simulate_tournament(teams)

        # * If the winner is in the dictionary of counts:
        if winner in counts:
            # * Increase their number of wins by one
            counts[winner] += 1
        else:
            # * Otherwise set counts winner equal to 1 (first victory)
            counts[winner] = 1

    # Print each team's chances of winning, according to simulation
    for team in sorted(counts, key=lambda team: counts[team], reverse=True):
        print(f"{team}: {counts[team] * 100 / N:.1f}% chance of winning")


def simulate_game(team1, team2):
    """Simulate a game. Return True if team1 wins, False otherwise."""
    rating1 = team1["rating"]
    rating2 = team2["rating"]
    probability = 1 / (1 + 10 ** ((rating2 - rating1) / 600))
    return random.random() < probability


def simulate_round(teams):
    """Simulate a round. Return a list of winning teams."""
    winners = []

    # Simulate games for all pairs of teams
    for i in range(0, len(teams), 2):
        if simulate_game(teams[i], teams[i + 1]):
            winners.append(teams[i])
        else:
            winners.append(teams[i + 1])

    return winners


def simulate_tournament(teams):
    """Simulate a tournament. Return name of winning team."""
    # TODO
    # * Keep simulating rounds until we have gotten down to one team
    # * len give us the number of items in the list
    while len(teams) > 1:

        # * set the simulated round to be the new value of a variable teams
        teams = simulate_round(teams)

    # * Access the winning team and the value for the team key in the CSV file
    return teams[0]["team"]


if __name__ == "__main__":
    main()
