// Modifies the volume of an audio file

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

// Number of bytes in .wav header
const int HEADER_SIZE = 44;

// uint8_t type to represent a byte
typedef uint8_t BYTE;

// int16_t type to store an audio sample
typedef int16_t AUDIOSAMPLE;

int main(int argc, char *argv[])
{
    // Check command-line arguments
    if (argc != 4)
    {
        printf("Usage: ./volume input.wav output.wav factor\n");
        return 1;
    }

    // Open files and determine scaling factor
    FILE *input = fopen(argv[1], "r");
    if (input == NULL)
    {
        printf("Could not open file.\n");
        return 1;
    }

    FILE *output = fopen(argv[2], "w");
    if (output == NULL)
    {
        printf("Could not open file.\n");
        return 1;
    }

    float factor = atof(argv[3]);

    // Create an array of 44 bytes to store the data from the WAV file header
    BYTE headerArray[HEADER_SIZE];

    // TODO: Copy header from input file to output file
    // fread read the 44 bytes and store the input's data in the array
    fread(headerArray, sizeof(BYTE), HEADER_SIZE, input);

    // Write the 44 bytes in the output file
    fwrite(headerArray, sizeof(BYTE), HEADER_SIZE, output);

    // TODO: Read samples from input file and write updated data to output file
    // Create a buffer variable in which to store audio sample.
    AUDIOSAMPLE buffer;

    // On success, fread() return the number of items read.
    // Only when size is 1, this number equals the number of bytes transferred .
    // If an error occurs, or the end of the file is reached, the return value is 0.
    while (fread(&buffer, sizeof(AUDIOSAMPLE), 1, input) == 1)
    {
        // Multiply each sample by the factor
        buffer = buffer * factor;

        // Write the new sample to the output file
        fwrite(&buffer, sizeof(AUDIOSAMPLE), 1, output);
    }

    // Close files
    fclose(input);
    fclose(output);
}
