import csv
import itertools
import sys

PROBS = {

    # Unconditional probabilities for having gene
    "gene": {
        2: 0.01,
        1: 0.03,
        0: 0.96
    },

    "trait": {

        # Probability of trait given two copies of gene
        2: {
            True: 0.65,
            False: 0.35
        },

        # Probability of trait given one copy of gene
        1: {
            True: 0.56,
            False: 0.44
        },

        # Probability of trait given no gene
        0: {
            True: 0.01,
            False: 0.99
        }
    },

    # Mutation probability
    "mutation": 0.01
}


def main():

    # Check for proper usage
    if len(sys.argv) != 2:
        sys.exit("Usage: python heredity.py data.csv")
    people = load_data(sys.argv[1])

    # Keep track of gene and trait probabilities for each person
    probabilities = { 
        person: {
            "gene": {
                2: 0,
                1: 0,
                0: 0
            },
            "trait": {
                True: 0,
                False: 0
            }
        }
        for person in people 
    }

    # Loop over all sets of people who might have the trait
    names = set(people)
    for have_trait in powerset(names): 

        # Check if current set of people violates known information
        fails_evidence = any(
            (people[person]["trait"] is not None and
             people[person]["trait"] != (person in have_trait))
            for person in names
        )
        if fails_evidence:
            continue

        # Loop over all sets of people who might have the gene
        for one_gene in powerset(names):
            for two_genes in powerset(names - one_gene): 

                # Update probabilities with new joint probability
                p = joint_probability(people, one_gene, two_genes, have_trait)
                update(probabilities, one_gene, two_genes, have_trait, p)

    # Ensure probabilities sum to 1
    normalize(probabilities)

    # Print results
    for person in people:
        print(f"{person}:")
        for field in probabilities[person]:
            print(f"  {field.capitalize()}:")
            for value in probabilities[person][field]:
                p = probabilities[person][field][value]
                print(f"    {value}: {p:.4f}")


def load_data(filename):
    """
    Load gene and trait data from a file into a dictionary.
    File assumed to be a CSV containing fields name, mother, father, trait.
    mother, father must both be blank, or both be valid names in the CSV.
    trait should be 0 or 1 if trait is known, blank otherwise.
    """
    data = dict()
    with open(filename) as f: 
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"]  
            data[name] = {
                "name": name,
                "mother": row["mother"] or None,
                "father": row["father"] or None,
                "trait": (True if row["trait"] == "1" else
                          False if row["trait"] == "0" else None)
            }
    return data


def powerset(s):
    """
    Return a list of all possible subsets of set s.
    """
    s = list(s)
    return [
        set(s) for s in itertools.chain.from_iterable(
            itertools.combinations(s, r) for r in range(len(s) + 1)
        )
    ]
    

def joint_probability(people, one_gene, two_genes, have_trait):
    """
    Compute and return a joint probability.

    The probability returned should be the probability that
        * everyone in set `one_gene` has one copy of the gene, and
        * everyone in set `two_genes` has two copies of the gene, and
        * everyone not in `one_gene` or `two_gene` does not have the gene, and
        * everyone in set `have_trait` has the trait, and
        * everyone not in set` have_trait` does not have the trait.
    """

    # Start with the probability is 100%.
    joint_prob = 1     

    # Loop over all people in the people dictionary
    for person in people: 
        
        # Save the mother and father of the person in variables                                   
        mother = people[person]["mother"]   
        father = people[person]["father"]   

        # Get the number of genes the person has calling the function gene_num
        gene_num = gene_number(person, one_gene, two_genes) 

        # If person has no parents, 
        if mother is None and father is None:
            # multiply joint_prob by the probability of having gene_num genes.
            joint_prob *= PROBS["gene"][gene_num] 
        else:
            # Initialize a dictionary of the probabilities of inheriting a gene from each parent
            inher_prob = dict.fromkeys([mother, father], 0)     
                                                        
            for parent in inher_prob: 
                if parent in two_genes:
                    # 99% chance of inheriting a gene from parent
                    inher_prob[parent] = 1 - PROBS["mutation"] 
                elif parent in one_gene:
                    # 50% chance of inheriting a gene from parent
                    inher_prob[parent] = 0.5 
                else:
                    # 1% chance of inheriting a gene from parent
                    inher_prob[parent] = PROBS["mutation"] 

            # Save the probability of inheriting a gene from the mother and father in variables
            father_prob = inher_prob[father]    
            mother_prob = inher_prob[mother]    

            if gene_num == 2:
                # 99% chance of inheriting a gene from each parent
                joint_prob *= father_prob * mother_prob

            elif gene_num == 1:
                # 50% chance of inheriting a gene from each parent
                joint_prob *= (mother_prob * (1 - father_prob) + \
                                 father_prob * (1 - mother_prob))
            else:
                # 1% chance of inheriting a gene from each parent
                joint_prob *= (1 - mother_prob) * (1 - father_prob)

        # Save the value of the trait in a variable
        person_trait = person in have_trait

        # Multiply joint_prob by the probability of having the trait.
        joint_prob *= PROBS["trait"][gene_num][person_trait] 

    return joint_prob

def gene_number(person, one_gene, two_genes):
    """
    Return the number of genes a person has.
    """
    # If person is in two_genes, return 2, if person is in one_gene, return 2, else return 0
    return 2 if person in two_genes else 1 if person in one_gene else 0  


def update(probabilities, one_gene, two_genes, have_trait, p):
    """
    Add to `probabilities` a new joint probability `p`.
    Each person should have their "gene" and "trait" distributions updated.
    Which value for each distribution is updated depends on whether
    the person is in `have_gene` and `have_trait`, respectively.
    """

    # Update probabilities with new joint probability
    for person in probabilities:
        gene_num = gene_number(person, one_gene, two_genes)
        person_trait = person in have_trait

        # Update the probabilities of having a gene and having the trait
        probabilities[person]["gene"][gene_num] += p    
        probabilities[person]["trait"][person_trait] += p


def normalize(probabilities):
    """
    Update `probabilities` such that each probability distribution
    is normalized (i.e., sums to 1, with relative proportions the same).
    """

    # Normalize probabilities
    for person in probabilities:
        # For each field (gene and trait) in the dictionary of probabilities,
        for field in probabilities[person]:  
            # Sum all fields in the dictionary
            total = sum(probabilities[person][field].values()) 
            # For each value in the distribution,
            for value in probabilities[person][field]:
                # Divide the value by the total to normalize and update the value
                probabilities[person][field][value] /= total 


if __name__ == "__main__":
    main()
