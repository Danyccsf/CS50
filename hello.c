#include <stdio.h>
#include <cs50.h>

int main(void)
{
    // Prompt user's name
    string name = get_string("What's your name?\n");

    // Greet
    printf("hello, %s\n", name);
}