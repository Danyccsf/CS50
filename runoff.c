#include <cs50.h>
#include <stdio.h>
#include <string.h>

// Max voters and candidates
#define MAX_VOTERS 100
#define MAX_CANDIDATES 9

// preferences[i][j] is jth preference for voter i
int preferences[MAX_VOTERS][MAX_CANDIDATES];

// Candidates have name, vote count, eliminated status
typedef struct
{
    string name;
    int votes;
    bool eliminated;
}
candidate;

// Array of candidates
candidate candidates[MAX_CANDIDATES];

// Numbers of voters and candidates
int voter_count;
int candidate_count;

// Function prototypes
bool vote(int voter, int rank, string name);
void tabulate(void);
bool print_winner(void);
int find_min(void);
bool is_tie(int min);
void eliminate(int min);

int main(int argc, string argv[])
{
    // Check for invalid usage
    if (argc < 2)
    {
        printf("Usage: runoff [candidate ...]\n");
        return 1;
    }

    // Populate array of candidates
    candidate_count = argc - 1;
    if (candidate_count > MAX_CANDIDATES)
    {
        printf("Maximum number of candidates is %i\n", MAX_CANDIDATES);
        return 2;
    }
    for (int i = 0; i < candidate_count; i++)
    {
        candidates[i].name = argv[i + 1];
        candidates[i].votes = 0;
        candidates[i].eliminated = false;
    }

    voter_count = get_int("Number of voters: ");
    if (voter_count > MAX_VOTERS)
    {
        printf("Maximum number of voters is %i\n", MAX_VOTERS);
        return 3;
    }

    // Keep querying for votes
    for (int i = 0; i < voter_count; i++)
    {

        // Query for each rank
        for (int j = 0; j < candidate_count; j++)
        {
            string name = get_string("Rank %i: ", j + 1);

            // Record vote, unless it's invalid
            if (!vote(i, j, name))
            {
                printf("Invalid vote.\n");
                return 4;
            }
        }

        printf("\n");
    }

    // Keep holding runoffs until winner exists
    while (true)
    {
        // Calculate votes given remaining candidates
        tabulate();

        // Check if election has been won
        bool won = print_winner();
        if (won)
        {
            break;
        }

        // Eliminate last-place candidates
        int min = find_min();
        bool tie = is_tie(min);

        // If tie, everyone wins
        if (tie)
        {
            for (int i = 0; i < candidate_count; i++)
            {
                if (!candidates[i].eliminated)
                {
                    printf("%s\n", candidates[i].name);
                }
            }
            break;
        }

        // Eliminate anyone with minimum number of votes
        eliminate(min);

        // Reset vote counts back to zero
        for (int i = 0; i < candidate_count; i++)
        {
            candidates[i].votes = 0;
        }
    }
    return 0;
}

// Record preference if vote is valid
bool vote(int voter, int rank, string name)
{
    // TODO
    int index = MAX_CANDIDATES + 1;     // Initial arbitrary index of a candidate

    // loop through the candidates
    for (int i = 0; i < candidate_count; i++)
    {
        // If name matchs the name of a candidate,
        if (strcmp(candidates[i].name, name) == 0)
        {
            // Update the index of the candidate
            index = i;
            break;
        }
    }

    // If the index doesn't change, there is no matchs for a candidate's name
    if (index == MAX_CANDIDATES + 1)
    {
        return false;
    }

    // The voter is going to have the i candidate as their rank preference
    preferences[voter][rank] = index;
    return true;
}

// Tabulate votes for non-eliminated candidates
void tabulate(void)
{
    // TODO
    // Every voter votes for their top-preferred candidate
    for (int voter = 0; voter < voter_count; voter++)
    {
        for (int rank = 0; rank < candidate_count; rank++)
        {
            int i = preferences[voter][rank];

            // If the candidate has not already been eliminated,
            if (candidates[i].eliminated == false)
            {
                // Increase the votes for a candidate
                candidates[i].votes++;
                break;
            }
        }
    }
    return;
}

// Print the winner of the election, if there is one
bool print_winner(void)
{
    // TODO
    for (int i = 0; i < candidate_count; i++)
    {
        // If any candidate has more than half of the vote, their name should be printed
        if (candidates[i].votes > candidate_count / 2)
        {
            printf("%s\n", candidates[i].name);
            return true;
        }
    }
    return false;
}

// Return the minimum number of votes any remaining candidate has
int find_min(void)
{
    // TODO
    int min = MAX_VOTERS * MAX_CANDIDATES + 1;  // Initial arbitrary minimun number of votes of a candidate

    for (int i = 0; i < candidate_count; i++)
    {
        // If the candidate is in the election and has the fewest number of votes
        if ((candidates[i].votes < min) && (candidates[i].eliminated == false))
        {
            // Return the minimum vote total for a candidate who is in the election.
            min = candidates[i].votes;
        }
        return 0;
    }
    return 4;
}

// Return true if the election is tied between all candidates, false otherwise
bool is_tie(int min)
{
    // TODO
    int ne_vote = 0;                // Initial non eliminated candidate's vote
    int ne_votes_counter = 0;       // Number of non eliminated votes
    int ties_counter = 0;           // Number of ties in the election

    for (int i = 0; i < candidate_count; i++)
    {
        // If the candidate is in the election
        if (candidates[i].eliminated == false)
        {
            // Update its non eliminated vote and the number of non eliminated votes
            ne_vote = candidates[i].votes;
            ne_votes_counter++;
        }
    }

    for (int i = 0; i < candidate_count; i++)
    {
        // If the candidate is in the election and its votes is iqual to the last non eliminated vote
        if ((candidates[i].eliminated == false) && (candidates[i].votes == ne_vote))
        {
            // Update the number of ties
            ties_counter++;
        }
    }

    // If every candidate remaining in the election has the same number of votes
    if (ties_counter == ne_votes_counter)
    {
        return true;
    }
    return false;
}

// Eliminate the candidate (or candidates) in last place
void eliminate(int min)
{
    // TODO
    for (int i = 0; i < candidate_count; i++)
    {
        // If the candidate(s) has the min number of votes
        if (candidates[i].votes == min)
        {
            // Eliminate that candidate
            candidates[i].eliminated = true;
        }
    }
}
