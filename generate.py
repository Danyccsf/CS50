import sys

from crossword import *


class CrosswordCreator():

    def __init__(self, crossword):
        """
        Create new CSP crossword generate.
        """
        self.crossword = crossword
        self.domains = {
            var: self.crossword.words.copy()
            for var in self.crossword.variables
        }

    def letter_grid(self, assignment):
        """
        Return 2D array representing a given assignment.
        """
        letters = [
            [None for _ in range(self.crossword.width)]
            for _ in range(self.crossword.height)
        ]
        for variable, word in assignment.items():
            direction = variable.direction
            for k in range(len(word)):
                i = variable.i + (k if direction == Variable.DOWN else 0)
                j = variable.j + (k if direction == Variable.ACROSS else 0)
                letters[i][j] = word[k]
        return letters

    def print(self, assignment):
        """
        Print crossword assignment to the terminal.
        """
        letters = self.letter_grid(assignment) 
        for i in range(self.crossword.height):
            for j in range(self.crossword.width):
                if self.crossword.structure[i][j]:
                    print(letters[i][j] or " ", end="") 
                else:
                    print("█", end="")
            print()

    def save(self, assignment, filename):
        """
        Save crossword assignment to an image file.
        """
        from PIL import Image, ImageDraw, ImageFont
        cell_size = 100
        cell_border = 2
        interior_size = cell_size - 2 * cell_border
        letters = self.letter_grid(assignment)

        # Create a blank canvas
        img = Image.new(
            "RGBA", 
            (self.crossword.width * cell_size, 
             self.crossword.height * cell_size),
            "black" 
        )
        font = ImageFont.truetype("assets/fonts/OpenSans-Regular.ttf", 80)
        draw = ImageDraw.Draw(img)

        for i in range(self.crossword.height):
            for j in range(self.crossword.width):

                rect = [ 
                    (j * cell_size + cell_border,
                     i * cell_size + cell_border),
                    ((j + 1) * cell_size - cell_border,
                     (i + 1) * cell_size - cell_border)
                ]
                if self.crossword.structure[i][j]:
                    draw.rectangle(rect, fill="white")
                    if letters[i][j]:
                        w, h = draw.textsize(letters[i][j], font=font) 
                        draw.text(
                            (rect[0][0] + ((interior_size - w) / 2), 
                             rect[0][1] + ((interior_size - h) / 2) - 10), 
                            letters[i][j], fill="black", font=font
                        )

        img.save(filename)

    def solve(self):
        """
        Enforce node and arc consistency, and then solve the CSP.
        """
        self.enforce_node_consistency()
        self.ac3()
        return self.backtrack(dict())

    def enforce_node_consistency(self):
        """
        Update `self.domains` such that each variable is node-consistent.
        (Remove any values that are inconsistent with a variable's unary
         constraints; in this case, the length of the word.)
        """

        # for each variable in domains, initialize list of words to remove
        for variable in self.domains.keys():                 
            remove_words = []    

            # for each word in domain of variable,
            for word in self.domains[variable]: 

                # if length of word is not equal to length of variable, 
                # append word to list of words to remove     
                if len(word) != variable.length:        
                    remove_words.append(word)    

            # for each word in list of words to remove, remove word from domain of variable
            for word in remove_words:                  
                self.domains[variable].remove(word)      
                 

    def revise(self, x, y):
        """
        Make variable `x` arc consistent with variable `y`.
        To do so, remove values from `self.domains[x]` for which there is no
        possible corresponding value for `y` in `self.domains[y]`.

        Return True if a revision was made to the domain of `x`; return
        False if no revision was made.
        """ 
        
        # if x and y overlap, get the index of the overlap in x and y
        if self.crossword.overlaps[x, y] is not None:                                             
            i = self.crossword.overlaps[x, y][0]        
            j = self.crossword.overlaps[x, y][1]        
            
            # initialize list of words to remove from domain of x and y
            remove_words = []                                                      

            # for each word in domain of x and y,
            for word_x in self.domains[x]:          
                for word_y in self.domains[y]:

                    # if the letters at the overlap index in x and y are not the same            
                    if word_x[i] != word_y[j]: 

                        # add word to list of words to remove from domain of x and return True          
                        remove_words.append(word_x)           
                        return True

                    # otherwise, break out of loop
                    else:                                   
                        break    

            # for each word in list of words to remove from domain of x, 
            for word in remove_words:  

                # remove word from domain of x and return False                             
                self.domains[x].remove(word)    

            return False

        # Otherwise, if x and y do not overlap, return False
        else:
            return False
            

    def ac3(self, arcs=None):
        """
        Update `self.domains` such that each variable is arc consistent.
        If `arcs` is None, begin with initial list of all arcs in the problem.
        Otherwise, use `arcs` as the initial list of arcs to make consistent.

        Return True if arc consistency is enforced and no domains are empty;
        return False if one or more domains end up empty.
        """

        # initialize queue of arcs to check for consistency
        arcs_queue = []   

        # if arcs is not None,  
        if arcs is not None:    

            # for each arc in arcs append arc to queue of arcs                                                                     
            for arc in arcs:                                
                arcs_queue.append(arc)

        # otherwise, if arcs is None                 
        else:

            # for each variable x in domains,                                                                                                                    
            for x in self.domains.keys():   

                # for each variable y in domains,                     
                for y in self.domains.keys(): 

                    # if x and y are not the same variable, append arc to queue of arcs                    
                    if x != y:                              
                        arcs_queue.append((x, y))
        
        # while queue of arcs is not empty, pop arc from queue of arcs  
        while len(arcs_queue) > 0:                  
            x, y = arcs_queue.pop(0) 

            # if arc is revised,               
            if self.revise(x, y): 

                # if domain of x is empty, return False              
                if len(self.domains[x]) == 0:    
                    return False 

                # for each neighbor of x that is not y, append arc to queue of arcs                  
                for z in self.crossword.neighbors(x) - {y}:     
                    arcs_queue.append((z, x))  

        # return True if arc consistency is enforced and no domains are empty      
        return True                                          


    def assignment_complete(self, assignment):
        """
        Return True if `assignment` is complete (i.e., assigns a value to each
        crossword variable); return False otherwise.
        """
        
        # if the length of the assignment is equal to the length of the variables,
        # meaning that the assignment is complete return True
        if len(assignment) == len(self.crossword.variables): 
            return True

        # otherwise, return False
        else:
            return False


    def consistent(self, assignment):
        """
        Return True if `assignment` is consistent (i.e., words fit in crossword
        puzzle without conflicting characters); return False otherwise.
        """

        # for each variable in assignment,
        for x in assignment.keys(): 
            # if the length of the word in the assignment 
            # is not equal to the length of the variable, return False
            if len(assignment[x]) != x.length: 
                return False

            # for each neighbor of the variable in the assignment,
            for y in self.crossword.neighbors(x): 

                # if the neighbor is in the assignment,
                if y in assignment.keys(): 

                    # get the words in assignment for variable and neighbor
                    variable = assignment[x]  
                    neighbor = assignment[y]

                    # get the indexes of overlap 
                    i = self.crossword.overlaps[x, y][0]  
                    j = self.crossword.overlaps[x, y][1]  

                    # if the letters at the overlap index in the words are not the same, 
                    # return False
                    if variable[i] != neighbor[j]: 
                        return False

        # otherwise, return True
        return True                             


    def order_domain_values(self, var, assignment):
        """
        Return a list of values in the domain of `var`, in order by
        the number of values they rule out for neighboring variables.
        The first value in the list, for example, should be the one
        that rules out the fewest values among the neighbors of `var`.
        """

        # dictionary of values and number of values ruled out
        values = {}
        
        # for each variable in domains of var
        for variable in self.domains[var]:  

            # if variable is not in assignment, initialize counter as 0              
            if variable not in assignment:            
                counter = 0 

                # for each neighbor of var,                  
                for neighbor in self.crossword.neighbors(var):  

                    # if variable is in domain of neighbor, increment counter by 1
                    if variable in self.domains[neighbor]:    
                        counter += 1    

                # add variable and counter to values dictionary
                values[variable] = counter  

            # otherwise, continue to next iteration         
            else:                                   
                continue 
            
        # return sorted values dictionary by values in ascending order                           
        return sorted(values, key=lambda key: values[key])      


    def select_unassigned_variable(self, assignment):
        """
        Return an unassigned variable not already part of `assignment`.
        Choose the variable with the minimum number of remaining values
        in its domain. If there is a tie, choose the variable with the highest
        degree. If there is a tie, any of the tied variables are acceptable
        return values.
        """

        # get the unassigned variables in the crossword. 
        unassig_variables = self.crossword.variables - assignment.keys() 

        # for each unassigned variable in the crossword,
        for variable in unassig_variables:

            # get the number of remaining values in the variable's domain
            num_rem_values = {variable: len(self.domains[variable])}

        # sort the dictionary by the values in ascending order
        sort_num_rem_values = sorted(num_rem_values.items(), key=lambda x: x[1])

        # Get the number of variables with the same number of remaining values
        num_variables = len(sort_num_rem_values)

        # if there is no tie,
        if num_variables == 1 or sort_num_rem_values[0][1] != sort_num_rem_values[1][1]:

           #  return the variable with the minimum number of remaining values in its domain
            return sort_num_rem_values[0][0]

        # otherwise, if there is a tie, choose the variable with the highest degree
        else:
            # for variable in unassigned_variables, get the degree of the variable
            for variable in unassig_variables:

                # get the degree of each variable in the crossword
                num_degrees = {variable: len(self.crossword.neighbors(variable))}
            
            # sort the dictionary by the values in descending order
            sort_num_degrees = sorted(num_degrees.items(), key=lambda x: x[1], reverse=True)

            # Return the first element in the sorted list
            return sort_num_degrees[0][0]



    def backtrack(self, assignment):
        """
        Using Backtracking Search, take as input a partial assignment for the
        crossword and return a complete assignment if possible to do so.

        `assignment` is a mapping from variables (keys) to words (values).

        If no assignment is possible, return None.
        """

        # If the assignment is complete, return the assignment
        if self.assignment_complete(assignment):
            return assignment

        # Select an unassigned variable
        un_var = self.select_unassigned_variable(assignment)

        # For every value in the domain of the variable
        for value in self.order_domain_values(un_var, assignment):
                
                # Add the value to the assignment
                assignment[un_var] = value
    
                # If the assignment is consistent
                if self.consistent(assignment):
    
                    # Use recursion to continue the assignment
                    result = self.backtrack(assignment)
    
                    # If the result is not None, return the result
                    if result is not None:
                        return result
    
                # Remove the value from the assignment
                assignment.pop(un_var)

        # If the assignment is not consistent, return None
        return None


def main():

    # Check usage
    if len(sys.argv) not in [3, 4]:
        sys.exit("Usage: python generate.py structure words [output]")

    # Parse command-line arguments
    structure = sys.argv[1]
    words = sys.argv[2]
    output = sys.argv[3] if len(sys.argv) == 4 else None

    # Generate crossword
    crossword = Crossword(structure, words)
    creator = CrosswordCreator(crossword)
    assignment = creator.solve()

    # Print result
    if assignment is None:
        print("No solution.")
    else:
        creator.print(assignment)
        if output:
            creator.save(assignment, output)


if __name__ == "__main__":
    main()
