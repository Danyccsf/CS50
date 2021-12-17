from cs50 import get_string


def main():

    # Get input words from user.
    Text1 = get_string("Text: ")

    tot_letters = get_letters_num(Text1)
    tot_words = get_words_num(Text1)
    tot_sentences = get_sentences_num(Text1)

    L = (tot_letters / tot_words) * 100
    S = (tot_sentences / tot_words) * 100

    index = round((0.0588 * L) - (0.296 * S) - 15.8)

    if (index >= 16):
        print("Grade 16+")
    elif (index < 1):
        print("Before Grade 1")
    else:
        print(f"Grade {index}")


# Calculate the number of letters
def get_letters_num(Text):

    # Initialize the number of letters
    global letters
    letters = 0

    for i in range(0, len(Text)):
        # check whether a character is alphabetical
        if (Text[i]).isalpha():
            letters += 1
        else:
            letters += 0
    return letters


# Calculate the number of words
def get_words_num(Text):

    # Initialize the number of words and spaces
    global words
    words = 0
    spaces = 0

    for i in range(0, len(Text)):
        # Check for spaces to count them
        if (Text[i] == ' '):
            spaces += 1
        else:
            spaces += 0

    # Check if there is no a character typed
    if (letters == 0):
        words = 0
        return words

    # The number of words is the number of spaces + 1
    else:
        words = spaces + 1
        return words


# Calculate the number of sentences
def get_sentences_num(Text):

    # Initialize the number of sentences and special characters
    global sentences
    sentences = 0
    spc_char = 0

    for i in range(0, len(Text)):

        # Check for periods, exclamation marks, and question marks to count them
        if ((Text[i] == '.') or (Text[i] == '!') or (Text[i] == '?')):
            spc_char += 1
        else:
            spc_char += 0

    # The number of sentences is iqual to the number of special characters
    sentences = spc_char
    return sentences


# Call main function
if __name__ == "__main__":
    main()