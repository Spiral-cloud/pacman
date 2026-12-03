""" config.py
 
"""

from enum import Enum

class Mode(Enum):
    RANDOM = 0,
    Agent = 1
    DEPTH = 2
    A = 3
    GREEDY = 4
    BREADTH = 5
     # Add more options here

LOOP_DELAY = 500 # reduce this to speed-up the game. (Is in milliseconds)

# The code we have provided, creates two pacmen. Both of them select RANDOM headings.
# The length of the PACMEN_MODES array determines how many pacmen are created (and the content controls what mode the pacmen are in).
# You will want to change this when evaluating your approaches.
PACMEN_MODES = [Mode.A, Mode.GREEDY] 

MAX_LIVES = 3

NUMBER_OF_PELLETS = 50

NUMBER_OF_GHOSTS = 7

LEVEL = 2

# see map.py for the different levels. We have provided you with 2 levels (you can create more).
if LEVEL == 0:
    NUMBER_OF_COLUMNS = 25
    NUMBER_OF_ROWS = 10
elif LEVEL == 1:
    NUMBER_OF_COLUMNS = 30
    NUMBER_OF_ROWS = 20
elif LEVEL == 2:
    NUMBER_OF_COLUMNS = 40
    NUMBER_OF_ROWS = 30
else:
    NUMBER_OF_COLUMNS = 30
    NUMBER_OF_ROWS = 20
