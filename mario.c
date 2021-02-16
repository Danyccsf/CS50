#include <stdio.h>
#include <cs50.h>

int main(void)
{
    //Prompt user for height
    // If height is less than 1 or greater than 8 (or not an integer), go back one step
    int n;
    do
    {
        n = get_int("Height: ");
    }
    while (n < 1 || n > 8);

    //Iterate from 1 through height:
    //On iteration i, print i hashes and then a newline
    for (int i = 0; i < n; i++)
    {
        // print spaces before hastags
        for (int k = 0; k < n - i; k++)
        {
            printf(" ");
        }

        for (int j = 0; j < i + 1; j++)
        {
            printf("#");
        }

        // print the “gap” between adjacent pyramids equal to the width of two hashes
        printf("  ");

        for (int q = 0; q < i + 1; q++)
        {
            printf("#");
        }

        printf("\n");
    }
}