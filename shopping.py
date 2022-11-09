import csv
import sys

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

TEST_SIZE = 0.4 


def main():

    # Check command-line arguments
    if len(sys.argv) != 2:
        sys.exit("Usage: python shopping.py data")

    # Load data from spreadsheet and split into train and test sets
    evidence, labels = load_data(sys.argv[1])
    X_train, X_test, y_train, y_test = train_test_split(
        evidence, labels, test_size=TEST_SIZE
    )

    # Train model and make predictions
    model = train_model(X_train, y_train)
    predictions = model.predict(X_test)
    sensitivity, specificity = evaluate(y_test, predictions)

    # Print results
    print(f"Correct: {(y_test == predictions).sum()}")
    print(f"Incorrect: {(y_test != predictions).sum()}")
    print(f"True Positive Rate: {100 * sensitivity:.2f}%")
    print(f"True Negative Rate: {100 * specificity:.2f}%")


def load_data(filename):
    """
    Load shopping data from a CSV file `filename` and convert into a list of
    evidence lists and a list of labels. Return a tuple (evidence, labels).

    evidence should be a list of lists, where each list contains the
    following values, in order:
        - Administrative, an integer
        - Administrative_Duration, a floating point number
        - Informational, an integer
        - Informational_Duration, a floating point number
        - ProductRelated, an integer
        - ProductRelated_Duration, a floating point number
        - BounceRates, a floating point number
        - ExitRates, a floating point number
        - PageValues, a floating point number
        - SpecialDay, a floating point number
        - Month, an index from 0 (January) to 11 (December)
        - OperatingSystems, an integer
        - Browser, an integer
        - Region, an integer
        - TrafficType, an integer
        - VisitorType, an integer 0 (not returning) or 1 (returning)
        - Weekend, an integer 0 (if false) or 1 (if true)

    labels should be the corresponding list of labels, where each label
    is 1 if Revenue is true, and 0 otherwise.
    """
    # open CSV filename
    with open(filename) as f:       # open file
        reader = csv.reader(f)      # read file
        next(reader)                # skip header
        data = list(reader)         # create list of rows

    # create empty lists for evidence and labels
    evidence = []
    labels = []

    # loop through each row in data
    for row in data:
        # create empty list for evidence
        evidence_row = []

        # append evidence values to evidence list
        evidence_row.append(int(row[0]))                    # Administrative (integer)
        evidence_row.append(float(row[1]))                  # Administrative_Duration (float)
        evidence_row.append(int(row[2]))                    # Informational (integer)
        evidence_row.append(float(row[3]))                  # Informational_Duration (float)
        evidence_row.append(int(row[4]))                    # ProductRelated (integer)    
        evidence_row.append(float(row[5]))                  # ProductRelated_Duration
        evidence_row.append(float(row[6]))                  # BounceRates (float)
        evidence_row.append(float(row[7]))                  # ExitRates (float)
        evidence_row.append(float(row[8]))                  # PageValues (float)
        evidence_row.append(float(row[9]))                  # SpecialDay (float)
        evidence_row.append(month_to_int(row[10]))          # Month (integer)
        evidence_row.append(int(row[11]))                   # OperatingSystems (integer)                  
        evidence_row.append(int(row[12]))                   # Browser (integer)
        evidence_row.append(int(row[13]))                   # Region (integer)
        evidence_row.append(int(row[14]))                   # TrafficType (integer)
        evidence_row.append(visitor_type_to_int(row[15]))   # VisitorType (integer)
        evidence_row.append(weekend_to_int(row[16]))        # Weekend (integer)

        # append evidence_row to evidence
        evidence.append(evidence_row)

        # append label
        labels.append(int(row[17] == "TRUE"))               # Revenue (0 or 1)

    # return tuple (evidence, labels)
    return (evidence, labels)

def month_to_int(month):
    """
    Convert month string to integer.
    """
    # create dictionary of months and corresponding integers
    months = {
        "Jan": 0,
        "Feb": 1,
        "Mar": 2,
        "Apr": 3,
        "May": 4,
        "June": 5,
        "Jul": 6,
        "Aug": 7,
        "Sep": 8,
        "Oct": 9,
        "Nov": 10,
        "Dec": 11
    }

    # return corresponding integer value for month key
    return months[month]

def visitor_type_to_int(visitor_type):
    """
    Convert visitor type string to integer.
    """
    # If visitor type is "Returning_Visitor", return 1, otherwise return 0
    if visitor_type == "Returning_Visitor":
        return 1
    else:
        return 0

def weekend_to_int(weekend):
    """
    Convert weekend string to integer.
    """
    # If weekend is "TRUE", return 1, otherwise return 0
    if weekend == "TRUE":
        return 1
    else:
        return 0


def train_model(evidence, labels):
    """
    Given a list of evidence lists and a list of labels, return a
    fitted k-nearest neighbor model (k=1) trained on the data.
    """

    # create a KNeighborsClassifier model with k=1
    model = KNeighborsClassifier(n_neighbors=1)

    # fit model on data to train model
    model.fit(evidence, labels)

    # return the model
    return model


def evaluate(labels, predictions):
    """
    Given a list of actual labels and a list of predicted labels,
    return a tuple (sensitivity, specificity).

    Assume each label is either a 1 (positive) or 0 (negative).

    `sensitivity` should be a floating-point value from 0 to 1
    representing the "true positive rate": the proportion of
    actual positive labels that were accurately identified.

    `specificity` should be a floating-point value from 0 to 1
    representing the "true negative rate": the proportion of
    actual negative labels that were accurately identified.
    """

    # create variables for true positives, true negatives, false positives, and false negatives
    true_positives = 0
    true_negatives = 0
    false_positives = 0
    false_negatives = 0

    # loop through each label/prediction pair
    for i in range(len(labels)):
        # if label is 1 and prediction is 1, increment true positives
        if labels[i] == 1 and predictions[i] == 1:
            true_positives += 1
        # if label is 0 and prediction is 0, increment true negatives
        elif labels[i] == 0 and predictions[i] == 0:
            true_negatives += 1
        # if label is 1 and prediction is 0, increment false negatives
        elif labels[i] == 1 and predictions[i] == 0:
            false_negatives += 1
        # if label is 0 and prediction is 1, increment false positives
        elif labels[i] == 0 and predictions[i] == 1:
            false_positives += 1

    # calculate sensitivity and specificity
    sensitivity = true_positives / (true_positives + false_negatives)
    specificity = true_negatives / (true_negatives + false_positives)

    # return tuple (sensitivity, specificity)
    return (sensitivity, specificity)


if __name__ == "__main__":
    main()
