#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef unit8_t BYTE; // define BYTE as 8 bits

int main(int argc, char *argv[])
{
    // Accept a single command-line argument
    if (argc != 2)
    {
        printf("Usage: ./recover image\n");
        return 1;
    }

    else
    // Open the memory card
    char *input_file_name = argv[1];
    FILE *input_pointer = fopen(input_file_name, "r");

    if (input_pointer == NULL)
    {
        printf("Error: Could not open file %s\n", input_file_name);
            return 2;
    }
    // initialise Vs
    // create a buffer for a block of memory
    BYTE buffer[512];
    int counter = 0; // count no. files read/created
    FILE *img_pointer = NULL;
    char filename[8];

    // While there's still data left to read from the memory card
     // Repeat until end of card:
     while (fread(&buffer, 512, 1, input_pointer) == 1)
     {
         // If start of a new JPEG (0xff 0xd8 0xff 0xe*):
         if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff && (buffer[3] & 0xf0) == 0xe0)
         {
             // If not first JPEG, close previous
             if (!(count == 0))
             {
                 fclose(img_pointer);
             }
             // Initialise file
             sprintf(filename, "%03i.jpg", count);
             img_pointer = fopen(filename, "w");
             counter++;
         }
         // If JPEG has been found, write to file
         if (!(counter == 0))
         {
             fwrite(&buffer, 512, 1, img_pointer);
         }
     }
    // close files
    fclose(input_pointer);
    fclose(img_pointer);

    return 0;
}




