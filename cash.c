#include <stdio.h>
#include <cs50.h>
#include <math.h>

int main(void)
{
    // Prompt user for an amount of change.
    float dollars;
    do
    {
        dollars = get_float("Change owed: ");
    }
    while (dollars <= 0);

    // Convert the dolars to Cents and round cents to nearest penny
    int cents = round(dollars * 100);

    int q = 25;
    int d = 10;
    int n = 5;
    int p = 1;

    int coins = 0;

    // while we can use quarters, add a quarter,
    while (cents >= q)
    {
        // how much change would be left over
        cents = cents - q;

        // how many coins do you need in order to make change
        coins++;
    }

    // while we can use dimes, add a dime.
    while (cents >= d)
    {
        cents = cents - d;
        coins++;
    }

    // while we can use nickel, add a nickel.
    while (cents >= n)
    {
        cents = cents - n;
        coins++;
    }

    // while we can use penny, add a penny.
    while (cents >= p)
    {
        cents = cents - p;
        coins++;
    }

    // Print the minimun number of coins
    printf("Coins: %i\n", coins);
}