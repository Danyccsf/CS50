#include <stdio.h>
#include <cs50.h>
#include <math.h>
#include <stdlib.h>

int main(void)
{
    // Prompt for input.
    long long Number;

    do
    {
        Number = get_long("Number: ");

        if (Number <= 0)
        {
            printf("INVALID\n");
        }
    }
    while (Number <= 0);

    // Counting digits
    int Count = 2;
    long NumberA = Number;

    do
    {
        NumberA = NumberA / 10;
        ++Count;
    }
    while (NumberA >= 100) ;

    // Luhn's Algorithm
    long NumberB = Number;
    int Sum = 0;
    int Digit = 0;
    bool Check = false;

    // Iterate over all digits of number
    for (int i = 1; i <= Count; i++)
    {
        // To get each digit from the remainder of module
        Digit = NumberB % 10;

        // For the even positions of the number
        if (i % 2 == 0)
        {
            // When the product is greater than 9
            if (Digit * 2 > 9)
            {
                Sum = Sum + (Digit * 2) - 9;
            }
            else
            {
                Sum = Sum + (Digit * 2);
            }
        }
        // For the odd positions of the number
        else
        {
            Sum = Sum + Digit;
        }

        NumberB = NumberB / 10;
    }

    if (Sum % 10 == 0)
    {
        Check = true;
    }

    // Checking first digits
    if ((Count == 15) && (NumberA == 34 || NumberA == 37) && Check)
    {
        printf("AMEX\n");
    }
    else if ((Count == 16) && (NumberA >= 51 && NumberA <= 55) && Check)
    {
        printf("MASTERCARD\n");
    }
    else if ((Count == 16 || Count == 13) && ((NumberA /= 10) == 4) && Check)
    {
        printf("VISA\n");
    }
    else
    {
        printf("INVALID\n");
    }

}