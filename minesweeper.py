import itertools
import random


class Minesweeper():
    """
    Minesweeper game representation
    """

    def __init__(self, height=8, width=8, mines=8):

        # Set initial width, height, and number of mines
        self.height = height
        self.width = width
        self.mines = set()

        # Initialize an empty field with no mines
        self.board = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(False)
            self.board.append(row)

        # Add mines randomly
        while len(self.mines) != mines:
            i = random.randrange(height)
            j = random.randrange(width)
            if not self.board[i][j]:
                self.mines.add((i, j))
                self.board[i][j] = True

        # At first, player has found no mines
        self.mines_found = set()

    def print(self):
        """
        Prints a text-based representation
        of where mines are located.
        """
        for i in range(self.height):
            print("--" * self.width + "-")
            for j in range(self.width):
                if self.board[i][j]:
                    print("|X", end="")
                else:
                    print("| ", end="")
            print("|")
        print("--" * self.width + "-")

    def is_mine(self, cell):
        i, j = cell
        return self.board[i][j]

    def nearby_mines(self, cell):
        """
        Returns the number of mines that are
        within one row and column of a given cell,
        not including the cell itself.
        """

        # Keep count of nearby mines
        count = 0

        # Loop over all cells within one row and column
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):

                # Ignore the cell itself
                if (i, j) == cell:
                    continue

                # Update count if cell in bounds and is mine
                if 0 <= i < self.height and 0 <= j < self.width:
                    if self.board[i][j]:
                        count += 1

        return count

    def won(self):
        """
        Checks if all mines have been flagged.
        """
        return self.mines_found == self.mines


class Sentence():
    """
    Logical statement about a Minesweeper game
    A sentence consists of a set of board cells,
    and a count of the number of those cells which are mines.
    """

    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count

    def __eq__(self, other):
        return self.cells == other.cells and self.count == other.count

    def __str__(self):
        return f"{self.cells} = {self.count}"

    def known_mines(self):
        """
        Returns the set of all cells in self.cells known to be mines.
        """
        # If cells in the sentence are mines, return the set of all cells in the sentence.
        if len(self.cells)  == self.count:
            return set(self.cells)
        # Otherwise, return an empty set.
        else:
            return set()

    def known_safes(self):
        """
        Returns the set of all cells in self.cells known to be safe.
        """
        # If cells in the sentence are safe, return the set of all cells in the sentence.
        if self.count == 0:
            return set(self.cells)
        else:
            return set()

    def mark_mine(self, cell):
        """
        Updates internal knowledge representation given the fact that
        a cell is known to be a mine.
        """
        # If cell is in the sentence, the cell should be removed from the sentence.
        if cell in self.cells:
            self.cells.remove(cell)

            # Update the count of the sentence to reflect that a mine has been marked.
            self.count -= 1

        # Otherwise, no action is necessary.
        else:
            return None

    def mark_safe(self, cell):
        """
        Updates internal knowledge representation given the fact that
        a cell is known to be safe.
        """
        if cell in self.cells:
            self.cells.remove(cell)
        else:
            return None

class MinesweeperAI():
    """
    Minesweeper game player
    """

    def __init__(self, height=8, width=8):

        # Set initial height and width
        self.height = height
        self.width = width

        # Keep track of which cells have been clicked on
        self.moves_made = set()

        # Keep track of cells known to be safe or mines
        self.mines = set()
        self.safes = set()

        # List of sentences about the game known to be true
        self.knowledge = []

    def mark_mine(self, cell):
        """
        Marks a cell as a mine, and updates all knowledge
        to mark that cell as a mine as well.
        """
        # Add cell to mines set
        self.mines.add(cell)

        # For each sentence in knowledge base (KB), mark cell as mine
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        """
        Marks a cell as safe, and updates all knowledge
        to mark that cell as safe as well.
        """
        # Add cell to safes set
        self.safes.add(cell)

        # For each sentence in KB, mark cell as safe
        for sentence in self.knowledge:
            sentence.mark_safe(cell)


    def add_knowledge(self, cell, count):
        """
        Called when the Minesweeper board tells us, for a given
        safe cell, how many neighboring cells have mines in them.

        This function should:
            1) mark the cell as a move that has been made
            2) mark the cell as safe
            3) add a new sentence to the AI's knowledge base
               based on the value of `cell` and `count`
            4) mark any additional cells as safe or as mines
               if it can be concluded based on the AI's knowledge base
            5) add any new sentences to the AI's knowledge base
               if they can be inferred from existing knowledge
        """

        # Add cell to the set of moves made in the game.
        self.moves_made.add(cell)

        # Mark the cell as a safe cell.
        self.mark_safe(cell)

        # Set of all neighboring cells of cell
        neighbors = set()

        # Count of mines in neighbors
        mines_count = 0

        # Loop over all cells within one row and column to find neighboring cells.
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):

                # Create a tuple of the neighboring cell.
                neighbor_cell = (i, j)

                # If the neighboring cell is a mine, increment the count of mines.
                if neighbor_cell in self.mines:
                    mines_count += 1

                # Ignore the cell itself by continuing to the next iteration of the loop.
                if neighbor_cell == cell:
                    continue

                # if cell in bounds
                if 0 <= i < self.height and 0 <= j < self.width:

                    # if cell is not in the moves made
                    if neighbor_cell not in self.moves_made:

                        # if cell is not in the safes set and is not a mine,
                        if neighbor_cell not in self.safes and neighbor_cell not in self.mines:

                            # Add the neighboring cell to the set of neighbors.
                            neighbors.add(neighbor_cell)

        # If neighbors is not empty,
        if len(neighbors) != 0:

            # Create a new sentence with the neighbors and the count of mines.
            new_sentence = Sentence(neighbors, count - mines_count)

            # Add the new sentence to the AI’s KB.
            self.knowledge.append(new_sentence)

        # Based on KB, check b if new cells can be marked as safe or mines.
        # Loop over all sentences in the knowledge base.
        for sentence in self.knowledge:
            for cell in sentence.known_mines():

                # If the new sentence contains a cell that is known to be a mine,
                if cell not in self.mines:

                    # Mark the cell as a mine.
                    self.mark_mine(cell)

            for cell in sentence.known_safes():

                if cell not in self.safes:

                    # Mark the cell as a safe cell.
                    self.mark_safe(cell)

        # Add the new sentences inferred to the knowledge base using the subset method.
        for sentence in self.knowledge:
            for new_sentence in self.knowledge:

                # If the new sentence is not the same as the sentence in KB,
                if sentence != new_sentence:

                    # If the sentence is a subset of the new sentence,
                    if sentence.cells.issubset(new_sentence.cells):

                        # Remove the cells in the sentence from the new sentence.
                        new_sentence.cells -= sentence.cells

                        # Update the count of the new sentence.
                        new_sentence.count -= sentence.count

                    # If the new sentence is a subset of the sentence in KB,
                    elif new_sentence.cells.issubset(sentence.cells):

                        sentence.cells -= new_sentence.cells
                        sentence.count -= new_sentence.count


    def make_safe_move(self):
        """
        Returns a safe cell to choose on the Minesweeper board.
        The move must be known to be safe, and not already a move
        that has been made.

        This function may use the knowledge in self.mines, self.safes
        and self.moves_made, but should not modify any of those values.
        """
        # for each move in safes, if move is not in moves made return a move.
        for move in self.safes:
            if move not in self.moves_made:
                return move

        # Otherwise, if no safe move can be guaranteed, return None.
        return None


    def make_random_move(self):
        """
        Returns a move to make on the Minesweeper board.
        Should choose randomly among cells that:
            1) have not already been chosen, and
            2) are not known to be mines
        """
        # Set of all possible moves.
        moves = set()

        for i in range(self.height):
            for j in range(self.width):

                # Create a tuple of the neighboring cell.
                neighbor_cell = (i, j)

                # if move is not in moves made and is not in mines
                if neighbor_cell not in self.moves_made and neighbor_cell not in self.mines:

                    # add the cell to the list of possible moves.
                    moves.add(neighbor_cell)

            # if a safe move is not possible, return None.
            if len(moves) == 0:
                return None
            else:
                # Otherwise, return a ramdom move from the set of moves.
                move = random.choice(list(moves))
                return move
