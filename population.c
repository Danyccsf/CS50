#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // n is the number of years have passed
    int n = 0;

    // Prompt for start size
    int a;
    do
    {
        a = get_int("Start Size: ");
    }
    while (a < 9);

    // Prompt for end size
    int b;
    do
    {
        b = get_int("End Size: ");
    }
    while (b < a);

    // Calculate number of years until we reach threshold
    while (a < b)
    {
        a = a + (a/3) - (a/4);
        n++;
    }

    // Print number of years
    printf("The number of years is: %i\n", n);
}