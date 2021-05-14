#include <ctype.h>
#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>

int notdigits = 0;

int get_not_digits(string Text);

int main(int argc, string argv[])
{
    // Check that program was run with one command-line argument
    if(argc == 2)
    {
        string Text = argv[1];
        int notnumber = get_not_digits(Text);

        // If there is only decimal digits
        if(notnumber == 0)
        {
            // Convert that command-line argument from a string to an int
            int k = atoi(Text);  // "13" -> 13
            //printf("%i\n", k);

            // Prompt user for plaintext.
            string plaintext = get_string("plaintext: ");

            printf("ciphertext: ");

            // Iterate over each character of the plaintext:
            for (int i = 0, n = strlen(plaintext); i < n; i++)
            {
                // If it's an uppercase or lowercase letter, rotate it.
                if(isupper(plaintext[i]))
                {
                    printf("%c", ((plaintext[i] - 'A' + k) % 26) + 'A');
                }
                else if(islower(plaintext[i]))
                {
                    printf("%c", ((plaintext[i] - 'a' + k) % 26) + 'a');
                }
                else
                {
                    printf("%c", plaintext[i]);
                }
            }
            printf("\n");
        }
        else
        {
            printf("Usage: ./caesar key\n");
            return 1;
        }
    }
    else
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }
}

// Function that checks whether a character is not a decimal digit
int get_not_digits(string Text)
{
    // Iterate over the argument to make sure all characters are decimal digits
    for (int i = 0, n = strlen(Text); i < n; i++)
    {
        if (!isdigit(Text[i]))
        {
            notdigits++;
        }
        else
        {
            notdigits += 0;
        }
    }
    return notdigits;
}




