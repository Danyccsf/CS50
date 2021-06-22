#include <cs50.h>
#include <stdio.h>
#include <string.h>

// Max number of candidates
#define MAX 9

// Candidates have name and vote count
typedef struct
{
    string name;
    int votes;
}
candidate;

// Array of candidates
candidate candidates[MAX];

// Number of candidates
int candidate_count;

// Function prototypes
bool vote(string name);
void print_winner(void);

int main(int argc, string argv[])
{
    // Check for invalid usage
    if (argc < 2)
    {
        printf("Usage: plurality [candidate ...]\n");
        return 1;
    }

    // Populate array of candidates
    candidate_count = argc - 1;
    if (candidate_count > MAX)
    {
        printf("Maximum number of candidates is %i\n", MAX);
        return 2;
    }
    for (int i = 0; i < candidate_count; i++)
    {
        candidates[i].name = argv[i + 1];
        candidates[i].votes = 0;
    }

    int voter_count = get_int("Number of voters: ");

    // Loop over all voters
    for (int i = 0; i < voter_count; i++)
    {
        string name = get_string("Vote: ");

        // Check for invalid vote
        if (!vote(name))
        {
            printf("Invalid vote.\n");
        }
    }

    // Display winner of election
    print_winner();
}

// Update vote totals given a new vote
bool vote(string name)
{
    // TODO
    for (int i = 0; i < candidate_count; i++)
    {
        // If the name get it from a voter matches a name of a candidates
        if (strcmp(candidates[i].name, name) == 0)
        {
            // Increase the votes for a candidate
            candidates[i].votes++;
            return true;
        }
    }
    return false;
}

// Print the winner (or winners) of the election
void print_winner(void)
{
    // TODO
    int highestvote = 0;    // initial highest number of votes of a candidate
    int i = 0;              // initial index for a candidate

    // Logic for getting the highest number of votes of a candidate
    while (i < candidate_count)
    {
        if (candidates[i].votes > highestvote)
        {
            highestvote = candidates[i].votes;
        }
        i++;
    }

    // Print the name of the candidate who gets the hishest number of votes
    for (i = 0; i < candidate_count; i++)
    {
        if (candidates[i].votes == highestvote)
        {
            printf("%s\n", candidates[i].name);
        }
    }
    return;
}