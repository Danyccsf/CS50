#include <cs50.h>
#include <stdio.h>
#include <string.h>

// Max number of candidates
#define MAX 9

// preferences[i][j] is number of voters who prefer i over j
int preferences[MAX][MAX];

// locked[i][j] means i is locked in over j
bool locked[MAX][MAX];

// Each pair has a winner, loser
typedef struct
{
    int winner;
    int loser;
}
pair;

// Array of candidates
string candidates[MAX];
pair pairs[MAX * (MAX - 1) / 2];

int pair_count;
int candidate_count;

// Function prototypes
bool vote(int rank, string name, int ranks[]);
void record_preferences(int ranks[]);
void add_pairs(void);
void sort_pairs(void);
void lock_pairs(void);
void print_winner(void);

// Create_cycle function
bool create_cycle(int a, int b);

int main(int argc, string argv[])
{
    // Check for invalid usage
    if (argc < 2)
    {
        printf("Usage: tideman [candidate ...]\n");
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
        candidates[i] = argv[i + 1];
    }

    // Clear graph of locked in pairs
    for (int i = 0; i < candidate_count; i++)
    {
        for (int j = 0; j < candidate_count; j++)
        {
            locked[i][j] = false;
        }
    }

    pair_count = 0;
    int voter_count = get_int("Number of voters: ");

    // Query for votes
    for (int i = 0; i < voter_count; i++)
    {
        // ranks[i] is voter's ith preference
        int ranks[candidate_count];

        // Query for each rank
        for (int j = 0; j < candidate_count; j++)
        {
            string name = get_string("Rank %i: ", j + 1);

            if (!vote(j, name, ranks))
            {
                printf("Invalid vote.\n");
                return 3;
            }
        }

        record_preferences(ranks);

        printf("\n");
    }

    add_pairs();
    sort_pairs();
    lock_pairs();
    print_winner();
    return 0;
}

// Update ranks given a new vote
bool vote(int rank, string name, int ranks[])
{
    // TODO
    // * Iterate over candidates and check if name matches any in the array
    for (int i = 0; i < candidate_count; i++)
    {
        if (strcmp(name, candidates[i]) == 0)
        {
            ranks[rank] = i;
            return true;
        }
    }
    return false;
}

// Update preferences given one voter's ranks
void record_preferences(int ranks[])
{
    // TODO
    // * Update the global preferences array to add the current voter’s preferences.
    for (int i = 0; i < candidate_count; i++)
    {
        for (int j = i +1; j < candidate_count; j++)
        {
            preferences[ranks[i]][ranks[j]]++;
        }
    }
    return;
}

// Record pairs of candidates where one is preferred over the other
void add_pairs(void)
{
    // TODO
    // * Iterate over the preferences array.
    for (int i = 0; i < candidate_count; i++)
    {
        for (int j = 0; j < candidate_count; j++)
        {
            // * If the number of voters who prefer candidate i over candidate j
            // * is greater than the the number who prefer candidate j over candidate i,
            // * add the pair (i, j) to the pairs array.
            if (preferences[i][j] > preferences[j][i])
            {
                pair candidates_pair = {i, j};
                pairs[pair_count] = candidates_pair;

                // * Update the global variable pair_count to be the number of pairs of candidates.
                pair_count++;
            }
        }
    }
    return;
}

// Function pair_strength returns the strength of a pair of candidates.
int pair_strength(i)
{
    int pair_winner = pairs[i].winner;
    int pair_loser = pairs[i].loser;

    return preferences[pair_winner][pair_loser] ;
}

// Sort pairs in decreasing order by strength of victory
void sort_pairs(void)
{
    // TODO
    // * Reverse Selection Sort so we have descending order
    for (int i = pair_count - 1; i >= 0; i--)
    {
        int min_pair_strength = pair_strength(i);
        int min_i = i;

        // * Iterate over the pairs array
        for (int j = i - 1; j >= 0; j--)
        {
            // * If the strength of victory of the pair at index j is smaller than the pair at index i
            if (pair_strength(j) < min_pair_strength)
            {
                // * Swap the pairs.
                min_pair_strength = pair_strength(j);
                // * Update the pair at index to be the pair at index j.
                min_i = j;
            }
        }
        // * Swap the pair at min_i with the pair at index i.
        pair temp = pairs[min_i];
        pairs[min_i] = pairs[i];
        pairs[i] = temp;
    }
    return;
}

// Lock pairs into the candidate graph in order, without creating cycles
void lock_pairs(void)
{
    // TODO
    // * Create the locked graph, adding all edges in decreasing order of victory strength
    for (int i = 0; i < pair_count; i++)
    {
        int pair_winner = pairs[i].winner;
        int pair_loser = pairs[i].loser;

        // * If adding the pair does not create a cycle, locked the pair.
        if (!create_cycle(pair_winner, pair_loser))
        {
            locked[pair_winner][pair_loser] = true;
        }
    }
    return;
}

// * Boolean function to check if adding the pair would create a cycle
bool create_cycle(int winner, int loser)
{
    // * If there is an edge pointing from loser to winer, return true.
    if (locked[loser][winner] == true)
    {
        return true;
    }
    // * Iterates over the candidates array.
    for (int i = 0; i < candidate_count; i++)
    {
        // * If there is an edge pointing from loser to i and i to winner, return true.
        if (locked[loser][i] == true && create_cycle(winner, i))
        {
            return true;
        }
    }
    return false;
}

// Print the winner of the election
void print_winner(void)
{
    // TODO
    // Print out the name of the candidate who is the source of the graph.
    for (int i = 0; i < candidate_count; i++)
    {
        for (int j = 0; j < candidate_count; j++)
        {
            // * If there is an edge pointing from i to j, break out of the loop.
            if (locked[i][j])
            {
                break;
            }
            // * If j is the last candidate in the array, print the winner.
            else if (j == candidate_count - 1)
            {
                printf("%s\n", candidates[i]);
                return;
            }
        }
    }
    return;
}