#include <ctype.h>
#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <math.h>

int letters = 0;
int words = 0;
int sentences = 0;

int get_letters_num(string Text);
int get_words_num(string Text);
int get_sentences_num(string Text);

int main(void)
{
    // Get input words from user.
    string Text1 = get_string("Text: ");

    int tot_letters = get_letters_num(Text1);
    // printf("%i letter(s)\n", tot_letters);

    int tot_words = get_words_num(Text1);
    // printf("%i word(s)\n", tot_words);

    int tot_sentences = get_sentences_num(Text1);
    //printf("%i sentences(s)\n", tot_sentences);

    float L = (float) (tot_letters / tot_words) * 100;

    float S = (float) (tot_sentences / tot_words) * 100;

    float index = 0.0588 * L - 0.296 * S - 15.8;

    if (index >= 16)
    {
        printf("Grade 16+\n");
    }
    else if (index < 1)
    {
        printf("Before Grade 1\n");
    }
    else
    {
        printf("Grade %i\n", (int) round(index));
    }
}

// Calculate the number of letters
int get_letters_num(string Text)
{
    for (int i = 0; i < strlen(Text); i++)
    {
        // check whether a character is alphabetical
        if (isalpha(Text[i]))
        {
            letters++;
        }
        else
        {
            letters += 0;
        }
    }
    return letters;
}

// Calculate the number of words
int get_words_num(string Text)
{
    int spaces = 0;

    for (int i = 0; i < strlen(Text); i++)
    {
        // check for spaces to count them
        if (Text[i] == 32)
        {
            spaces++;
        }
        else
        {
            spaces += 0;
        }
    }
    // Check if there is no a character typed
    if (letters == 0)
    {
        words = 0;
        return words;
    }

    // the number of words is the number of spaces + 1
    else
    {
        words = spaces + 1;
        return words;
    }
}

// Calculate the number of sentences
int get_sentences_num(string Text)
{
    int spc_char = 0;

    for (int i = 0; i < strlen(Text); i++)
    {
        // check for . ! and ? to count them
        if ((Text[i] == 46) || (Text[i] == 33) || (Text[i] == 63))
        {
            spc_char++;
        }
        else
        {
            spc_char += 0;
        }
    }
    // The number of sentences is iqual to the number of these characters (. ! ?)
    sentences = spc_char;
    return sentences;
}