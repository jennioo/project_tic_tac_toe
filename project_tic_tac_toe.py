import random 
import math

class Player: 
    def __init__ (self, letter):
        self.letter = letter

    def get_move(self, game):    
        pass

class Randomcomputerplayer(Player):
    def __init__(self,letter):
        super().__init__(letter)

    def get_move(self,game):
        square= random.choice(game.available_move()) 
        return square

class Humanplayer(Player):
    def __init__ (self, letter):
        super().__init__(letter)

    def get_move(self,game):    
        valid_square = False
        val = None 
        while not valid_square:
            square = input(self.letter + '\'s turn. Input move(0-8):')
            
            try:
                val = int(square)
                if val not in game.available_move():
                    raise ValueError
            except ValueError:
                print(" Invalid square. Try again")
            else:
                valid_square = True    

        return val         