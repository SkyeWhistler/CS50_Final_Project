// Implements a dictionary's functionality
#include "dictionary.h"
#include <cs50.h>
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
} node;

// TODO: Choose number of buckets in hash table
const unsigned int N = 100000;

// Hash table
node *table[N];
int dict_size = 0;

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // TODO
    // hash the word to get hash value
    int hash_value = hash(word);
    // access the linked list
    node *n = table[hash_value];

    while (n != NULL)
    {
        // check match
        if (strcasecmp(word, n->word) == 0)
        {
            return true;
        }

        n = n->next;
    }
    return false;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    // TODO: Improve this hash function , we should be able to take a string and return an index
    // ---------------------
    long sum = 0;
    for (int i = 0; i < strlen(word); i++)
    {
        sum += tolower(word[i]);
    }
    return sum % N;
}

// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{

    // open file
    FILE *dict_pointer = fopen(dictionary, "r");
    if (dictionary == NULL)
    {
        printf("Was Unable to open %s\n", dictionary);
        return false;
    }
    char next_word[LENGTH + 1];

    // READ STRINGS ONE AT A TIME
    while (fscanf(dict_pointer, "%s", next_word) != EOF)
    {
        // CREATE NEW NODE FOR EACH WORD
        node *n = malloc(sizeof(node));
        if (n == NULL)
        {
            return false;
        }

        strcpy(n->word, next_word);
        int hash_value = hash(next_word);
        n->next = table[hash_value];
        table[hash_value] = n;
        dict_size++;
    }
    fclose(dict_pointer);
    return true;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    return dict_size;
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO
    // Iterate through buckets
    for (int i = 0; i < N; i++)
    {

        node *n = table[i];

        while (n != NULL)
        {
            // Create temp
            node *tmp = n;
            // Move cursor to next node
            n = n->next;
            // Free up temp
            free(tmp);
        }
        // If cursor is NULL
        if (n == NULL && i == N - 1)
        {
            return true;
        }
    }
    return false;
}
