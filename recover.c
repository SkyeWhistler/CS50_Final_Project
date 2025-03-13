#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

// typedef unit8_t BYTE; // define BYTE as 8 bits

// int main(int argc, char *argv[])
// {
//     // Accept a single command-line argument
//     if (argc != 2)
//     {
//         printf("Usage: ./recover image\n");
//         return 1;
//     }

//     else
//     // Open the memory card
//     char *input_file_name = argv[1];
//     FILE *input_pointer = fopen(input_file_name, "r");

//     if (input_pointer == NULL)
//     {
//         printf("Error: Could not open file %s\n", input_file_name);
//             return 2;
//     }
//     // initialise Vs
//     // create a buffer for a block of memory
//     BYTE buffer[512];
//     int counter = 0; // count no. files read/created
//     FILE *img_pointer = NULL;
//     char filename[8];

//     // While there's still data left to read from the memory card
//      // Repeat until end of card:
//      while (fread(&buffer, 512, 1, input_pointer) == 1)
//      {
//          // If start of a new JPEG (0xff 0xd8 0xff 0xe*):
//          if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff && (buffer[3] & 0xf0) == 0xe0)
//          {
//              // If not first JPEG, close previous
//              if (!(count == 0))
//              {
//                  fclose(img_pointer);
//              }
//              // Initialise file
//              sprintf(filename, "%03i.jpg", count);
//              img_pointer = fopen(filename, "w");
//              counter++;
//          }
//          // If JPEG has been found, write to file
//          if (!(counter == 0))
//          {
//              fwrite(&buffer, 512, 1, img_pointer);
//          }
//      }
//     // close files
//     fclose(input_pointer);
//     fclose(img_pointer);

//     return 0;
// }

const int BLOCK_SIZE = 512;

int main(int argc, char *argv[])
{
    // Check for proper usage
    if (argc != 2)
    {
        printf("Usage: ./recover filename.raw\n");
        return 1;
    }

    // Open memory card
    FILE *file = fopen(argv[1], "r");

    if (file == NULL)
    {
        printf("Could not open %s.\n", argv[1]);
        return 1;
    }

    // Create buffer - pointer to where to store the read data
    typedef uint8_t BYTE;
    BYTE buffer[BLOCK_SIZE];

    // Counter for number of JPEGs found on the memory card
    int counter = 0;

    // Allocate enough bytes for the name of the file
    char *filename = malloc(8 * sizeof(char));

    // Output file
    FILE *output = NULL;

    // Loop through the data on the card and read every block of 512 bytes into a buffer
    while (fread(buffer, 1, BLOCK_SIZE, file) == BLOCK_SIZE)
    {
        // Check if it's the start of a new JPEG
        if (buffer[0] == 0xFF && buffer[1] == 0xD8 && buffer[2] == 0xFF && (buffer[3] & 0xF0) == 0xE0)
        {
            // If it's the first JPEG
            if (counter == 0)
            {
                // Start writing the first file - 000.jpg
                sprintf(filename, "%03i.jpg", counter);
                output = fopen(filename, "w");
                fwrite(buffer, 1, BLOCK_SIZE, output);

                counter++;
            }

            // If already found a JPEG
            else if (counter > 0)
            {
                // Close the current file and open up a new file to continue writing to
                fclose(output);
                sprintf(filename, "%03i.jpg", counter);
                output = fopen(filename, "w");
                fwrite(buffer, 1, BLOCK_SIZE, output);
                counter++;
            }
        }

        // If it's not the start of a new JPEG
        else if (counter > 0)
        {
            // Keep writing to it because it's the next 512 bytes block of the current JPEG
            fwrite(buffer, 1, BLOCK_SIZE, output);
        }
    }

    // Close remaining files
    free(filename);
    fclose(file);
    fclose(output);
}




