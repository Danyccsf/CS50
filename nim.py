import math
import random
import time


class Nim():    

    def __init__(self, initial=[1, 3, 5, 7]):   
        """
        Initialize game board.
        Each game board has
            - `piles`: a list of how many elements remain in each pile
            - `player`: 0 or 1 to indicate which player's turn
            - `winner`: None, 0, or 1 to indicate who the winner is
        """
        self.piles = initial.copy()        
        self.player = 0                            
        self.winner = None                          

    @classmethod                          
    def available_actions(cls, piles):  
        """
        Nim.available_actions(piles) takes a `piles` list as input
        and returns all of the available actions `(i, j)` in that state.

        Action `(i, j)` represents the action of removing `j` items
        from pile `i` (where piles are 0-indexed).
        """
        actions = set()                         
        for i, pile in enumerate(piles):        
            for j in range(1, pile + 1):        
                actions.add((i, j))             
        return actions                          

    @classmethod     
    def other_player(cls, player):      
        """
        Nim.other_player(player) returns the player that is not
        `player`. Assumes `player` is either 0 or 1.
        """
        return 0 if player == 1 else 1  

    def switch_player(self):
        """
        Switch the current player to the other player.
        """
        self.player = Nim.other_player(self.player)     

    def move(self, action):
        """
        Make the move `action` for the current player.
        `action` must be a tuple `(i, j)`.
        """
        pile, count = action        

        # Check for errors
        if self.winner is not None:     
            raise Exception("Game already won")
        elif pile < 0 or pile >= len(self.piles):   
            raise Exception("Invalid pile")
        elif count < 1 or count > self.piles[pile]:     
            raise Exception("Invalid number of objects")

        # Update pile
        self.piles[pile] -= count       
        self.switch_player()            

        # Check for a winner
        if all(pile == 0 for pile in self.piles):          
            self.winner = self.player               


class NimAI():  

    def __init__(self, alpha=0.5, epsilon=0.1): 
        """
        Initialize AI with an empty Q-learning dictionary,
        an alpha (learning) rate, and an epsilon rate.

        The Q-learning dictionary maps `(state, action)`
        pairs to a Q-value (a number).
         - `state` is a tuple of remaining piles, e.g. (1, 1, 4, 4)
         - `action` is a tuple `(i, j)` for an action
        """
        self.q = dict()         
        self.alpha = alpha      
        self.epsilon = epsilon  

    def update(self, old_state, action, new_state, reward): 
        """
        Update Q-learning model, given an old state, an action taken
        in that state, a new resulting state, and the reward received
        from taking that action.
        """
        old = self.get_q_value(old_state, action)           
        best_future = self.best_future_reward(new_state)    
        self.update_q_value(old_state, action, old, reward, best_future)    

    def get_q_value(self, state, action):       
        """
        Return the Q-value for the state `state` and the action `action`.
        If no Q-value exists yet in `self.q`, return 0.
        """
        # Get the Q-key for the Q-value in the Q-learning dictionary
        q_key = (tuple(state), action)      

        # If the Q-key is not in the Q-learning dictionary, return 0
        if q_key not in self.q:   
            return 0

        # Return the Q-value from the Q-learning dictionary
        q_value = self.q[q_key]   
        return q_value                             


    def update_q_value(self, state, action, old_q, reward, future_rewards):
        """
        Update the Q-value for the state `state` and the action `action`
        given the previous Q-value `old_q`, a current reward `reward`,
        and an estiamte of future rewards `future_rewards`.

        Use the formula:

        Q(s, a) <- old value estimate
                   + alpha * (new value estimate - old value estimate)

        where `old value estimate` is the previous Q-value,
        `alpha` is the learning rate, and `new value estimate`
        is the sum of the current reward and estimated future rewards.
        """

        # Get the Q-key for the Q-value in the Q-learning dictionary
        q_key = (tuple(state), action) 

        # Calculate new value estimate
        new_q = reward + future_rewards

        # Update the Q-value for the state `state` and the action `action`
        self.q[q_key] = old_q + self.alpha * (new_q - old_q)  


    def best_future_reward(self, state):
        """
        Given a state `state`, consider all possible `(state, action)`
        pairs available in that state and return the maximum of all
        of their Q-values.

        Use 0 as the Q-value if a `(state, action)` pair has no
        Q-value in `self.q`. If there are no available actions in
        `state`, return 0.
        """

        # Initialize the maximun Q-value to 0
        max_q_value = 0   
    
        # Get all possible actions in the state `state`
        posible_actions = list(Nim.available_actions(state))   

        # Iterate over all possible actions in the state `state` 
        for action in posible_actions:            
            # Get the Q-value for the `(state, action)` pair
            q_value = self.get_q_value(state, action)     
            
            # If the Q-value is greater than the current maximun Q-value, 
            if q_value > max_q_value:   
                # update the maximun Q-value                
                max_q_value = q_value 
            
            # Otherwise, continue to the next action                   
            else:
                continue    

        # Return the best future reward        
        return max_q_value     


    def choose_action(self, state, epsilon=True):
        """
        Given a state `state`, return an action `(i, j)` to take.

        If `epsilon` is `False`, then return the best action
        available in the state (the one with the highest Q-value,
        using 0 for pairs that have no Q-values).

        If `epsilon` is `True`, then with probability
        `self.epsilon` choose a random available action,
        otherwise choose the best action available.

        If multiple actions have the same Q-value, any of those
        options is an acceptable return value.
        """

        # Initialize best action (the one with the highest Q-value) to 0
        best_action = 0    

        # Initialize best Q-value to 0        
        best_q_value = 0  
        
        # Get all possible actions in the state `state`
        posible_actions = list(Nim.available_actions(state))
        
        # Iterate over all possible actions in the state `state` 
        for action in posible_actions:  
            # Get the Q-value for the `(state, action)` pair
            q_value = self.get_q_value(state, action)    

            # If the Q-value is greater than the current best Q-value, 
            # or if the best Q-value is 0, update the best action and the best Q-value
            if (q_value > best_q_value) or (best_q_value == 0): 
                best_action = action        
                best_q_value = q_value      

        # If `epsilon` is `False`, meaning that we are not using the epsilon-greedy algorithm,
        if epsilon == False:
            # return the best action available in the state
            return best_action

        # otherwise, with probability `self.epsilon` choose a random available action,
        else:

            # Generate a random number between 0 and 1
            random_number = random.random()

            # If the random number is less than `self.epsilon`, 
            if random_number < self.epsilon:
                # choose a random available action
                return random.choice(posible_actions)

            # Otherwise, choose the best action available
            else:
                return best_action


def train(n):
    """
    Train an AI by playing `n` games against itself.
    """

    player = NimAI()

    # Play n games
    for i in range(n):                          # Play `n` games           
        print(f"Playing training game {i + 1}") # i + 1 because i starts at 0
        game = Nim()                            # Create a new game

        # Keep track of last move made by either player
        last = {                        # `last` is a dictionary that keeps track of the last move made by either player                        
            0: {"state": None, "action": None},     # `last[0]` is the last move made by player 0
            1: {"state": None, "action": None}      # `last[1]` is the last move made by player 1
        }

        # Game loop
        while True:                        # While the game is not over

            # Keep track of current state and action
            state = game.piles.copy()       # `state` is the current state of the game. `game.piles.copy()` is a copy of the current piles
            action = player.choose_action(game.piles)   # `action` is the action chosen by the AI

            # Keep track of last state and action
            last[game.player]["state"] = state      # `last[game.player]["state"]` is the last state of the game for the current player
            last[game.player]["action"] = action    # `last[game.player]["action"]` is the last action of the game for the current player

            # Make move
            game.move(action)                       # Make the move chosen by the AI
            new_state = game.piles.copy()           # `new_state` is the new state of the game after the move

            # When game is over, update Q values with rewards
            if game.winner is not None:             # If the game is over
                player.update(state, action, new_state, -1)     # Update the Q-value for the last move made by the current player. -1 is the reward for losing
                player.update(                      # Update the Q-value for the last move made by the other player
                    last[game.player]["state"],     
                    last[game.player]["action"],
                    new_state,                      # The new state is the same as the last state
                    1                               # The reward is 1 because the other player lost 
                )
                break                               # Break the game loop

            # If game is continuing, no rewards yet
            elif last[game.player]["state"] is not None:
                player.update(
                    last[game.player]["state"],     # The old state is the last state
                    last[game.player]["action"],    # The action is the last action
                    new_state,                      # The new state is the current state
                    0                               # The reward is 0 because the game is not over
                )

    print("Done training")                      

    # Return the trained AI
    return player


def play(ai, human_player=None):
    """
    Play human game against the AI.
    `human_player` can be set to 0 or 1 to specify whether
    human player moves first or second.
    """

    # If no player order set, choose human's order randomly
    if human_player is None:
        human_player = random.randint(0, 1) # random.randint(a, b) returns a random integer between a and b, inclusive

    # Create new game
    game = Nim()

    # Game loop
    while True:

        # Print contents of piles
        print()
        print("Piles:")     
        for i, pile in enumerate(game.piles):   # `enumerate` returns the index and the value of each item in a list      
            print(f"Pile {i}: {pile}")          # Print the index and the value of each pile
        print()

        # Compute available actions
        available_actions = Nim.available_actions(game.piles)   # `available_actions` is a list of all the available actions in the current state
        time.sleep(1)                                           # Pause for 1 second to make the game more enjoyable

        # Let human make a move
        if game.player == human_player:
            print("Your Turn")
            while True:                                # Keep asking for a move until a valid move is made             
                pile = int(input("Choose Pile: "))      # Ask the user to choose a pile
                count = int(input("Choose Count: "))    # Ask the user to choose a count
                if (pile, count) in available_actions:  # If the move is valid
                    break                               # Break the loop
                print("Invalid move, try again.")

        # Have AI make a move
        else:
            print("AI's Turn")
            pile, count = ai.choose_action(game.piles, epsilon=False)   # `pile` and `count` are the pile and count chosen by the AI
            print(f"AI chose to take {count} from pile {pile}.")        # Print the move chosen by the AI

        # Make move
        game.move((pile, count))                           # Make the move chosen by the AI or the human

        # Check for winner
        if game.winner is not None:                         # If the game is over
            print()
            print("GAME OVER")
            winner = "Human" if game.winner == human_player else "AI"   # `winner` is the winner of the game
            print(f"Winner is {winner}")                
            return
