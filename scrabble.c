#include <ctype.h>
#include <cs50.h>
#include <stdio.h>
#include <string.h>

// Points assigned to each letter of the alphabet
int POINTS[] = {1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10};

int compute_score(string word);
int get_index(char C);

int main(void)
{
    // Get input words from both players
    string word1 = get_string("Player 1: ");
    string word2 = get_string("Player 2: ");

    // Score both words
    int score1 = compute_score(word1);
    int score2 = compute_score(word2);

    // TODO: Print the winner
    if (score1 > score2)
    {
        printf("Player1 wins!\n");
    }
    else if (score1 < score2)
    {
        printf("Player2 wins!\n");
    }
    else
    {
        printf("Tie!\n");
    }
}

int compute_score(string word)
{
    // TODO: Compute and return score for string
    int sum = 0;                                    // sum is the variable for scoring
    for (int i = 0, n = strlen(word); i < n; i++)   // iterate over the word
    {
        // Uppercase and lowercase letters should be given the same point values
        if (islower(word[i]))
        {
            // j variable index the position for POINTS[], base on the offset of any caracter and 'A'
            int j = toupper(word[i]) - 'A';
            sum += POINTS[j];
        }
        else if (isupper(word[i]))
        {
            int j = word[i] - 'A';
            sum += POINTS[j];
        }
        // Characters that are not letters should be given zero points.
        else
        {
            sum += 0;
        }
    }
    return sum;
}