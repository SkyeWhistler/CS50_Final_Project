#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef unit8_t BYTE; // define BYTE as 8 bits

int main(int argc, char *argv[])
{
    // Accept a single command-line argument
    if (argc != 2)
    {
        printf("Wrong usage \n");
        return 1;
    }


    // Open the memory card
    FILE *inputFile = fopen(argv[1], "r");

    if (inputFile == NULL)
    {
        printf("Could not open file\n");
            return 1;
    }

    // create a buffer for a block of memory
    BYTE buffer[512];
    int counter = 0; // count no. files read/created
    FILE *outputFile = NULL;
    char filename[8];

    // While there's still data left to read from the memory card
    while(fread(buffer, sizeof(BYTE), 512, inputFile) !=0)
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
            fwrite(buffer, sizeof(BYTE), 512, outputFile);
        }

    }
    // close files
    fclose(inputFile);
    fclose(outputFile);

    return 0;
}




