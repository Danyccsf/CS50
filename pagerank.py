import copy
import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2: 
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1]) 
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES) 
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:                      
            contents = f.read()                                                 
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)   
            pages[filename] = set(links) - {filename}                           

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(                  
            link for link in pages[filename]    
            if link in pages                    
        )   

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """

    # Initialize dictionary to store probability distribution
    tr_model = dict()

    # Number of links from current page
    links_num = len(corpus[page])   

    # If there are links from current page:
    if links_num:
        # Iterate over all pages in corpus 
        for p in corpus: 
            # Number of pages in corpus
            pages_num = len(corpus)  
            
            # Probability of choosing a page at random
            tr_model[p] = (1 - damping_factor) / pages_num  

        # Iterate over all links from current page
        for p in corpus[page]:    
            
            # Probability of choosing a link at random 
            tr_model[p] += damping_factor / links_num 

    # Otherwise, if there are no links from current page:
    else:
        for p in corpus:
            # Number of pages in corpus
            pages_num = len(corpus) 
            
            # Probability is equal for all pages
            tr_model[p] = 1 / pages_num 

    return tr_model


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """

    # Dictionary to store page ranks
    sample_pr = dict()

    # Iterate over all pages in corpus
    for page in corpus: 
        # Initialize all page ranks to 0 because they have not been visited yet
        sample_pr[page] = 0 
    
    # Save the list of pages in corpus
    pages_list = list(corpus.keys()) 
    
    # Choose a random page to start
    page = random.choice(pages_list) 
    
    # Iterate over n pages (i varies from 1 to n)
    for i in range(1, n):  
        # Save the transition model of the current page
        current_sample_pr = transition_model(corpus, page, damping_factor)
        
        for page in sample_pr: 
            # Update page ranks by averaging previous page ranks with current page ranks
            sample_pr[page] = ((i - 1) * sample_pr[page] + current_sample_pr[page]) / i
        
        # List of pages in sample_pr
        pages_list = list(sample_pr.keys()) 
        
        # List of probabilities in current_sample_pr
        prob_list = list(sample_pr.values())  
        
        # Choose a random page to visit next. 
        # K=1 means that only one page is chosen
        # [0] is used to extract the page name from the list
        page = random.choices(pages_list, prob_list, k=1)[0] 

    return sample_pr


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """

    # Dictionary to store page ranks
    iterate_pr = dict()
    
    # Save the number of pages in corpus to a variable
    pages_num = len(corpus)
    
    # Initialize page ranks with equal probability 
    for page in corpus:
        iterate_pr[page] = 1 / pages_num   
    
    # When there is no convergence (difference between previous and current page ranks > 0.001):
    control = True  
    
    # Iterate until convergence is reached: 
    while control:  
        # When there is convergence (difference between current and new page ranks < 0.001):
        control = False   
        
        # deepcopy is used to create a copy of iterate_pr without changing the original
        copy_pr = copy.deepcopy(iterate_pr) 

        for page in corpus:
            # Probability of choosing a page at random 
            pr_page = (1 - damping_factor) / pages_num

            # Probability of following a link from a page to another page
            pr_link = (damping_factor * sum_pageranks(corpus, iterate_pr, page))           
            
            # Update page ranks 
            iterate_pr[page] = pr_page + pr_link
            
            # Check if difference is greater than 0.001
            if abs(copy_pr[page] - iterate_pr[page]) > 0.001:
                # Enable control flag to iterate again
                control = True 

    return iterate_pr

def sum_pageranks(corpus, iterate_pr, page):
    """
    Return sum of page ranks of all pages that link to the current page
    """

    # Initialize sum of page ranks to 0
    sum_pr = 0

    for i in corpus: 
        # If current page i links to page 
        if page in corpus[i]: 
            # Number of links from current page
            links_num = len(corpus[i])
            
            # Add current page rank to sum of page ranks
            sum_pr += iterate_pr[i] / links_num

    return sum_pr


if __name__ == "__main__":
    main()
