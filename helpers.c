#include "helpers.h"
#include <math.h>
#include <stdbool.h>

#define MAXCOLORVALUE 255

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            // Takes the average of the red, green, and blue values
            int rgbtAvg = round((image[i][j].rgbtBlue + image[i][j].rgbtGreen + image[i][j].rgbtRed) / 3.0);

            // Applies the same value to all the colors to determine thr shade of grey for the new pixel
            image[i][j].rgbtBlue = image[i][j].rgbtGreen = image[i][j].rgbtRed = rgbtAvg;
        }
    }
    return;
}

// Convert image to sepia
void sepia(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            // Calculate the sepia color values
            int sepiaRed = round(.393 * image[i][j].rgbtRed + .769 * image[i][j].rgbtGreen + .189 * image[i][j].rgbtBlue);
            int sepiaGreen = round(.349 * image[i][j].rgbtRed + .686 * image[i][j].rgbtGreen + .168 * image[i][j].rgbtBlue);
            int sepiaBlue = round(.272 * image[i][j].rgbtRed + .534 * image[i][j].rgbtGreen + .131 * image[i][j].rgbtBlue);

            // Applies the new values to each color
            // fmin guarantees that the resulting rvalues will be numbers between 0 and 255
            image[i][j].rgbtRed = fmin(sepiaRed, MAXCOLORVALUE);
            image[i][j].rgbtBlue = fmin(sepiaBlue, MAXCOLORVALUE);
            image[i][j].rgbtGreen = fmin(sepiaGreen, MAXCOLORVALUE);
        }
    }
    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    // Temporary variable to storage
    RGBTRIPLE temp[height][width];

    // Iterate over every row of the image
    for (int i = 0; i < height; i++)
    {
        // Iterates the values from left to right in each row
        for (int x = 0, j = width - 1; j >= 0; j--, x++)
        {
            temp[i][x] = image[i][j];
        }
    }

    // Copy the values for the reflected image
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            image[i][j] = temp[i][j];
        }
    }
    return;
}

// This functions checls if the pixels are in the position's range of our image array
bool checkValidPixel(int i, int j, int height, int width)
{
    return i >= 0 && i < height && j >= 0 && j < width;
}

// This function returns the pixel with our blur filter applied
RGBTRIPLE getNewPixel(int i, int j, int height, int width, RGBTRIPLE image[height][width])
{
    // Initialize the pixel's values and the number of valid pixels.
    int blueValue = 0;
    int greenValue = 0;
    int redValue = 0;
    int validPixels = 0;

    // For a given pixel, we are going to move through the positions of the valid adjacent pixels
    // This moves one step back and one step forward
    for (int si = -1; si <= 1; si++)
    {
        for ( int sj = -1; sj <= 1; sj++)
        {
            // Update the new pixels
            int newi = i + si;
            int newj = j + sj;

            // Call the function to verify if a pixel is valid
            if (checkValidPixel(newi, newj, height, width))
            {
                // Increase the number of valid pixels and add all new pixel values
                validPixels++;
                blueValue += image[newi][newj].rgbtBlue;
                greenValue += image[newi][newj].rgbtGreen;
                redValue += image[newi][newj].rgbtRed;
            }
        }
    }
    RGBTRIPLE newpixel;

    // Averages the value of pixels and return the new value of them
    newpixel.rgbtBlue = round((float) blueValue / validPixels);
    newpixel.rgbtGreen = round((float) greenValue / validPixels);
    newpixel.rgbtRed = round((float) redValue / validPixels);

    return newpixel;
}


// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{
    // Create a new image to storage the changes
    RGBTRIPLE newimage[height][width];

    // Iterate through the column and row
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            newimage[i][j] = getNewPixel(i, j, height, width, image);
        }
    }

    // Copy the values of the new image to the original image
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            image[i][j] = newimage[i][j];
        }
    }
    return;
}
