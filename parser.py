import nltk
import sys


TERMINALS = """
Adj -> "country" | "dreadful" | "enigmatical" | "little" | "moist" | "red"
Adv -> "down" | "here" | "never"
Conj -> "and" | "until"
Det -> "a" | "an" | "his" | "my" | "the"
N -> "armchair" | "companion" | "day" | "door" | "hand" | "he" | "himself"
N -> "holmes" | "home" | "i" | "mess" | "paint" | "palm" | "pipe" | "she"
N -> "smile" | "thursday" | "walk" | "we" | "word"
P -> "at" | "before" | "in" | "of" | "on" | "to"
V -> "arrived" | "came" | "chuckled" | "had" | "lit" | "said" | "sat"
V -> "smiled" | "tell" | "were"
"""

NONTERMINALS = """
S -> NP VP | VP | S P S | S Conj S | 
NP -> N | Det N | Det NP | P NP | Adj NP | Adv NP | Conj NP | N NP | N Adv
VP -> V | V NP | Adv VP | V Adv
"""

# S -> NP VP => A sentence with a noun phrase and a verb phrase
# S -> VP => A sentence with a verb phrase only
# S -> S P S => Prepositions can be used to connect sentences
# S -> S Conj S => A sentence with simpler ones connected with Conj
# NP -> N => A noun phrase with a noun
# NP -> Det N or Det NP => A noun phrase with a determiner and a noun
# NP -> Det NP => A noun phrase with a determiner and a noun phrase
# NP -> P NP => A noun phrase with a preposition and a noun phrase
# NP -> Adj NP => A noun phrase with an adjective and a noun phrase
# NP -> Adv NP => A noun phrase may be described by an adverb
# NP -> Conj NP => A noun phrase with a conjunction and a noun phrase
# NP -> N NP => A noun phrase with a noun and a noun phrase
# NP -> N Adv => A noun phrase may be described by an adverb
# VP -> V => A verb phrase with a verb
# VP -> V NP => A verb phrase with a verb and a noun phrase (object) 
# VP -> Adv VP or V Adv => A verb phrase may be described by an adverb or an adverb may follow a verb

grammar = nltk.CFG.fromstring(NONTERMINALS + TERMINALS)  
parser = nltk.ChartParser(grammar)                        


def main():

    # If filename specified, read sentence from file
    if len(sys.argv) == 2:             
        with open(sys.argv[1]) as f:    
            s = f.read()                

    # Otherwise, get sentence as input
    else:
        s = input("Sentence: ")         

    # Convert input into list of words
    s = preprocess(s)                   

    # Attempt to parse sentence
    try:                                
        trees = list(parser.parse(s))   
    except ValueError as e:             
        print(e)                        
        return                          
    if not trees:                               
        print("Could not parse sentence.")      
        return                                  

    # Print each tree with noun phrase chunks
    for tree in trees:                      
        tree.pretty_print()                 

        print("Noun Phrase Chunks")         
        for np in np_chunk(tree):           
            print(" ".join(np.flatten()))   


def preprocess(sentence):
    """
    Convert `sentence` to a list of its words.
    Pre-process sentence by converting all characters to lowercase
    and removing any word that does not contain at least one alphabetic
    character.
    """

    # Initialize list of words 
    words = [] 

    # Tokenize the sentence and store this list of words in tokens. 
    tokens = nltk.word_tokenize(sentence)  

    # Iterates over each token in tokens
    for token in tokens:  
        # If token is alphabetic, append token to words (list) as lowercase
        if token.isalpha():
            words.append(token.lower()) 

    # Return list of words
    return words


def np_chunk(tree):
    """
    Return a list of all noun phrase chunks in the sentence tree.
    A noun phrase chunk is defined as any subtree of the sentence
    whose label is "NP" that does not itself contain any other
    noun phrases as subtrees.
    """

    # Initialize chunks as an empty list
    chunks = [] 

    # For each subtree in tree
    for subtree in tree:      
        
        # Check if the subtree has a NP label and store the result in has_NP
        has_NP = check_NP(subtree)

        # If the subtree does not have any NP label, continue
        if not has_NP: 
            continue
        
        #  if the subtree has the label NP, VP or S 
        if subtree.label() in ["NP", "VP", "S"]: 

            # Get a list of noun phrase labels in the subtree and store it in sub_subtree
            sub_subtree = np_chunk(subtree) 
            
            # For each noun_phrase in sub_subtree append the noun_phrase to chunks  
            for noun_phrase in sub_subtree:   
                chunks.append(noun_phrase) 

    # If the tree has the label NP and does not have any NP label in its subtree,
    if tree.label() == "NP" and not has_NP:
        # append the tree to chunks
        chunks.append(tree)

    # Return the list of noun phrase chunks
    return chunks   

def check_NP(subtree):
    """
    Return True if any 'subtree' has the label "NP" and False otherwise. 
    """ 
    
    # If the subtree has the label 'NP', return True
    if subtree.label() == 'NP':
        return True

    # If the subtree has only one element and the label is not a sentence return False
    if len(subtree) == 1 and subtree.label() != "S":
        return False 

    # Iterate over each sub_subtree in subtree
    for sub_subtree in subtree: 
        # Check if the sub_subtree has a NP label
        if check_NP(sub_subtree):  
            return True     
                
    # If the subtree does not have any NP label, then return False
    return False


if __name__ == "__main__":
    main()
