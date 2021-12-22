# This program identifies to whom a sequence of DNA belongs.

import csv        # Module for reading CSV files into memory.
import sys        # Module gives us access to sys.argv


def main():

    # # Ensure correct usage:
    if len(sys.argv) != 3:

        # Print an error message and exit.
        print("Usage: python dna.py data.csv sequence.txt")
        sys.exit(1)

    # Open the files as text files.
    # .csv file is second argument and .txt file is third argument
    database_file = open(sys.argv[1])
    dna_file = open(sys.argv[2])

    # DictionaryReader class allows us to read the CSV database file.
    database_reader = csv.DictReader(database_file)

    # Get STRs from header of database file
    # fieldnames is a list of the header names in the CSV file.
    # 1: ignores the name column to get only the STRs columns
    strs = database_reader.fieldnames[1:]

    # copy contents of dna_file into string dna and close dna_file
    dna = dna_file.read()
    dna_file.close()

    # Create dictionary to store STR counts
    dna_dictionary = {}

    # Loop over each STR in strs
    for str in strs:
        # Call repeats function to count number of consecutive repeats
        dna_dictionary[str] = repeats(str, dna)

    # Search through csv file to find match
    for row in database_reader:

        # if there is match, print name and close the database_file.
        if matching(strs, dna_dictionary, row):
            print(row["name"])
            database_file.close()

            return

    # If there is no match, print No match and close the database_file.
    print("No match")
    database_file.close()


# repeat counts the number of consecutive repeats of a STR in a DNA sequence
def repeats(str, dna):

    # Initialize the maximum number of consecutive repeats to 0.
    max_repeats = 0

    # wnile there are still characters in the DNA sequence
    while str * (max_repeats + 1) in dna:

        # Increment the maximum number of consecutive repeats.
        max_repeats += 1

    return max_repeats


# Check if the STR counts in the DNA sequence match the STR counts in the CSV file
def matching(strs, dna_dictionary, row):

    # Loop over each STR in strs
    for str in strs:

        # int(x) takes the string x and turns into an integer.
        if dna_dictionary[str] != int(row[str]):

            return False

    return True


if __name__ == "__main__":
    main()