#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>                         // Library added for defining a type uint8_t

#define BLOCK_SIZE 512                      // Define each block size in 512 B
typedef uint8_t BYTE;                       // create a new type to store a byte of data (8-bit unsigned integer)

int main(int argc, char *argv[])
{
    // Check if the number of arguments is correct
    if (argc != 2)
    {
        printf("Usage: ./recover image\n");
        exit(1);
    }

    // Open the memory card
    FILE *raw = fopen(argv[1], "r");

    // Check if the file exits
    if (raw == NULL)
    {
        printf("File could not be opened.\n");
        exit(1);
    }

    BYTE buffer[BLOCK_SIZE];            // Create a buffer or array of 512 bytes
    char filename[8];                   // Create a Buffer for filename
    FILE *image;                        // New file we are writing to
    int countjpg = 0;                   // Counter to keep track the current jpeg we are writing to

    // Read 512 bytes into a buffer and epeat until the end of the card
    // 1 means that it was a succeful reading
    while (fread(buffer, BLOCK_SIZE, 1, raw) == 1)
    {
        // Check if the current block is a JPEG, looking at the first 4 bytes
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff && (buffer[3] & 0xf0) == 0xe0)
        {
            // If it is not the first JPEG, close the previous file
            if (countjpg != 0)
            {
                fclose(image);
            }

            // Create the name of the files. // If first JPEG, start writing 000.JPG
            sprintf(filename, "%03i.jpg", countjpg++);

            // Open up a new file
            image = fopen(filename, "w");

            // keep writing the buffer (next 512 byte block) of this JPEG
            fwrite(buffer, BLOCK_SIZE, 1, image);
        }

        // If there is a jpg file write the buffer of this
        else if (countjpg > 0)
        {
            fwrite(buffer, BLOCK_SIZE, 1, image);
        }
    }
}