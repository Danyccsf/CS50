// Implements a dictionary's functionality

#include <stdbool.h>

#include "dictionary.h"

#include <ctype.h>          // * for isalpha() and tolower() functions
#include <string.h>         // * for strlen() and strcmp() functions
#include <stdlib.h>         // * for malloc() and free() functions
#include <stdio.h>          // * for printf() function
#include <strings.h>        // * for str_toupper() function


// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
}
node;

// Number of buckets in hash table
// * The maximun ASCII value will be the value of z times LENGTH (maximun word length)
const unsigned int N = 'z' * (LENGTH + 1);        // * + 1 to include the '\0' character

// Hash table
node *table[N];

// * Number of words in dictionary
unsigned int word_count = 0;

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // TODO
    // * Hash the word to get the index
    int index = hash(word);

    // * Access the linked list at that index in the hash table
    node *cursor = table[index];

    // * Traverse linked list, looking for the word
    while (cursor != NULL) {
        // * If the word is found, return true
        if (strcasecmp(cursor->word, word) == 0) {
            return true;
        }
        cursor = cursor->next;          // * Otherwise, move to next node
    }
    return false;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    // TODO
    // * We use a function that Math using all the letters
    int sum = 0;                    // * Initialize the variable for adding the ASCII values

    // * Iterate through the word and add the ASCII values
    for (int i = 0; i < strlen(word); i++) {
        sum += tolower(word[i]);    // * tolower make sure the word is lowercase
    }
    return (sum % N);           // * sum % N avoids exceeding the size of the table
}

// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{
    // TODO
    // * Open the dictionary file for reading and return a FILE pointer
    FILE *file = fopen(dictionary, "r");

    // * If file is NULL, returns false
    if (file == NULL) {
        return false;
    }

    // * Read strings from file one at a time
    // * Declare word with a size of LENGTH as in the header file + 1 for the null terminator
    char word[LENGTH + 1];

    // * While fscanf does not reach the end of file, create a new node for each word
    while (fscanf(file, "%s", word) != EOF) {
        node *new_node = malloc(sizeof(node));

        // * If new_node is NULL, returns false
        if (new_node == NULL) {
            return false;
        }

        strcpy(new_node->word, word);       // * Copy the word to the new node
        new_node->next = NULL;              // * Set to NULL the last node
        int index = hash(word);             // * Get the index of the word

        // * Insert node into the hash table at that location
        new_node->next = table[index];

        // * If the index is not empty, update the head of the linked list
        if (table[index] != NULL) {
            new_node->next = table[index];

            // * Update the table to point to the new node
            table[index] = new_node;
        }

        // * If the index is empty, set table to point to the new node
        else{
            table[index] = new_node;
        }
        word_count++;          // * Increment the number of words
    }

    // * Close the file and return true
    fclose(file);
    return true;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    // TODO
    return word_count;          // * Return the number of words
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO
    // * Free the linked list
    // * Iterate through the table and free each node
    for (int i = 0; i < N; i++) {

        node *head = table[i];          // * Get the head pointer of the linked list
        node *cursor = head;            // * The cursor pointer points to the head
        node *tmp = head;               // * Temporary pointer points to the head to avoid losing it

        // * While the cursor is not NULL, free the node
        while (cursor != NULL) {
            cursor = cursor->next;      // * Move to the next node
            free(tmp);                  // * Free the node
            tmp = cursor;               // * Move temporary pointer to join with the cursor
        }
    }
    return true;
}