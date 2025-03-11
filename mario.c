#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // prompt user for pyramid height
    int height, row, column, space;
    do
    {
        height = get_int("Height: ");
    }
    while (height < 1 || height > 8);

    // build pyramid
    for (row = 0; row < height; row++)
    {
        for (space = 0; space < height; space++)
        {
            if (row + space < height - 1)
                printf(" ");
            else
                printf("#");
        }
        printf("\n");
    }

  }



