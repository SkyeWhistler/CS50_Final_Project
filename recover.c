#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[])
{
    // Accept a single command-line argument
    if (argc != 2)
    {
        printf("Usage: ./recover FILE\n");
        return 1;
    }


    // Open the memory card
    FILE *card = fopen(argv[1], "r");

    if (card == NULL)
    {
        printf("Could not open %s.\n", argv[1]);
            return 1;
    }

    // create a buffer for a block of memory
    uint8_t buffer[512];
    int counter = 0; // count no. files read/created
    FILE *outputFile = 0;
    char filename[8];

    // While there's still data left to read from the memory card
    while(fread(buffer, sizeof(uint8_t), 512, card))
    {
        // Create JPEGs from the data
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff && (buffer[3] & 0xf0) == 0xe0)
        {
            sprintf(filename, "%03i.jpg", counter); // for creating a new file
            outputFile = fopen(filename, "w");
            counter++;
        }
        else if (outputFile != NULL)
        {
            fwrite(buffer, sizeof( uint8_t), 512, outputFile);
        }

    }
    // close files
    fclose(card);
    fclose(outputFile);

    return 0;
}




