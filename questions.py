import nltk
import sys

import os
import string
import math

FILE_MATCHES = 1
SENTENCE_MATCHES = 1


def main():

    # Check command-line arguments
    if len(sys.argv) != 2:
        sys.exit("Usage: python questions.py corpus")

    # Calculate IDF values across files
    files = load_files(sys.argv[1])
    file_words = {
        filename: tokenize(files[filename])
        for filename in files
    }
    file_idfs = compute_idfs(file_words)

    # Prompt user for query
    query = set(tokenize(input("Query: ")))

    # Determine top file matches according to TF-IDF
    filenames = top_files(query, file_words, file_idfs, n=FILE_MATCHES)

    # Extract sentences from top files
    sentences = dict()
    for filename in filenames:
        for passage in files[filename].split("\n"):
            for sentence in nltk.sent_tokenize(passage):
                tokens = tokenize(sentence)
                if tokens:
                    sentences[sentence] = tokens

    # Compute IDF values across sentences
    idfs = compute_idfs(sentences)

    # Determine top sentence matches
    matches = top_sentences(query, sentences, idfs, n=SENTENCE_MATCHES)
    for match in matches:
        print(match)


def load_files(directory):
    """
    Given a directory name, return a dictionary mapping the filename of each
    `.txt` file inside that directory to the file's contents as a string.
    """

    # Create an empty dictionary of files
    dict_filenames = dict()

    # Return a list of filenames in a directory
    list_filenames = os.listdir(directory)

    for filename in list_filenames:

        # Return a path to the file by joining the directory and the filename
        path_function = os.path.join(directory, filename)

        # Open the file
        with open(path_function, mode='r', encoding='utf-8') as f:

            # Read the file and add it to the files dictionary
            dict_filenames[filename] = f.read()

    return dict_filenames


def tokenize(document):
    """
    Given a document (represented as a string), return a list of all of the
    words in that document, in order.

    Process document by coverting all words to lowercase, and removing any
    punctuation or English stopwords.
    """

    # Create an empty list of words
    list_words = []

    # Tokenize the document (split it into words)
    tokenized = nltk.word_tokenize(document)

    # Create an empty list of lowercase words
    tokenized_lower = []

    # For each word in the tokenized document add the lowercase word to the list
    for word in tokenized:
         tokenized_lower.append(word.lower())

    # Returns a string of punctuation
    punctuation = string.punctuation

    # Returns a list of stopwords
    stopwords = nltk.corpus.stopwords.words("english")

    # For each word in the tokenized document
    for word in tokenized_lower:
        # If the word is not in the punctuation list and the word is not in the stopwords list
        if word not in punctuation and word not in stopwords:
            # Add the word to the list of words
            list_words.append(word)

    # Return the list of words
    return list_words


def compute_idfs(documents):
    """
    Given a dictionary of `documents` that maps names of documents to a list
    of words, return a dictionary that maps words to their IDF values.

    Any word that appears in at least one of the documents should be in the
    resulting dictionary.
    """

    # create an empty dictionary
    dict_idfs = dict()

    # document_length is the number of documents
    document_length = len(documents)

    # create an empty set of words
    set_words = set()

    # For each name of the document in the documents dictionary
    for document_name in documents:
        # For each word in the document
        for word in documents[document_name]:
            # add the word to the set of words
            set_words.add(word)

    # for each word in the set of words
    for word in set_words:

        # initialize the word count to 0
        word_count = 0

        # for each document name in the documents dictionary
        for document_name in documents:
            # if the word is in the document name add 1 to the word count
             if word in documents[document_name]:
                 word_count += 1

        # calculate the IDF of the word
        idf = math.log(document_length / word_count)

        # add the word and its IDF to the idfs dictionary
        dict_idfs[word] = idf

    # Return the idfs dictionary
    return dict_idfs


def top_files(query, files, idfs, n):
    """
    Given a `query` (a set of words), `files` (a dictionary mapping names of
    files to a list of their words), and `idfs` (a dictionary mapping words
    to their IDF values), return a list of the filenames of the the `n` top
    files that match the query, ranked according to tf-idf.
    """

    # Create an empty dictionary to store the file matches
    filematch = dict()

    # Iterate through the files dictionary
    for file in files:
        # Iterate through the query set
        for word in query:
            # If the word is in the file
            if word in files[file]:
                # If the file is not in the filematch dictionary, add the file to it with a value of 1
                if file not in filematch:
                    filematch[file] = 1
                # Otherwise, add 1 to the value of the file in the filematch dictionary
                else:
                    filematch[file] += 1

    # For each file in the filematch dictionary, calculate the tf-idf value
    for file in filematch:
        filematch[file] = filematch[file] * idfs[word]

    # Sort the filematch dictionary by the value
    filematch = sorted(filematch.items(), key=lambda x: x[1], reverse=True)

    # Create an empty list
    topfiles = []

    # For each file in the filematch dictionary, add the file to the topfiles list
    for file in filematch:
        topfiles.append(file[0])

    # Return the topfiles list
    return topfiles


def top_sentences(query, sentences, idfs, n):
    """
    Given a `query` (a set of words), `sentences` (a dictionary mapping
    sentences to a list of their words), and `idfs` (a dictionary mapping words
    to their IDF values), return a list of the `n` top sentences that match
    the query, ranked according to idf. If there are ties, preference should
    be given to sentences that have a higher query term density.
    """

    # Create an empty dictionary to store the scores of each sentence
    scores = dict()

    # For each sentence in the sentences dictionary
    for sentence in sentences:
        # Create an empty dictionary to store the scores of each sentence
        score = dict()

        # Initialize the idf and query term density (qtd) scores to 0
        score['idf'] = 0
        score['qtd'] = 0

        # Calculate the number of words in the sentence
        sentence_length = len(sentences[sentence])

        # Initialize the number of matched words to 0
        word_matches = 0

        # For each word in the query
        for word in query:
            # If the word is in the sentence
            if word in sentences[sentence]:
                # Add the idf score of the word to the sentence score
                score['idf'] += idfs[word]
                # Add 1 to the number of matched words
                word_matches += 1

        # Calculate the query term density score
        score['qtd'] = word_matches / sentence_length

        # Add the sentence and its scores to the scores dictionary
        scores[sentence] = score

    # Sort the scores dictionary by the idf and qtd scores in descending order
    sorted_sentences = sorted(scores, key = lambda k: (scores[k]['idf'], scores[k]['qtd']), reverse = True)

    # Take the top n sentences
    top_n_sentences = sorted_sentences[:n]

    # Return the top n sentences
    return top_n_sentences


if __name__ == "__main__":
    main()

