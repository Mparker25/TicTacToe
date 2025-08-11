# Brainstorming Solutions

1. Says to write a program to play every game, but that's slight wordplay distraction. Basically we should be getting every possible outcome of a tic-tac-toe game. We can either do that by playing the game or populate every outcome using probability
   a. Populating every outcome can be tricky becuase it could prove difficult to differtiate invalid game states. (Example: outcomes that started from X vs starting from O)
   b. Playing the game might be less efficient but it's more straight-forward as it prevents invalid game states.

## Explore all possible outcomes and filter invalid boards

1. If the rules are easily defined, it might be easier to generate every possible outcome and use the rules and logic to validate/invalidate each board. It's probablity. so with 9 squares and each square can be 3 options, that would be either 3^9 options.
   1. This is wildly inefficient attempting to filter 3^9 options. 
   2. Most of these options would be invalid, and would require a heap of validation rules that make solving this more complex that the problem itself. 
   3. CLEVER idea, but overkill when simplicity would be more efficient and easier to implement.

## Recursively Play the game 

1. This option is simplist as we would have end cases that prevent the board from becoming invalid. 
   1. Basically it's easier to tell when someone wins vs when a board is invalid.

# Game Plan

1. Determine the different states for a winning game
2. Recursively play the game and get every option of the game
   1. Check for the winning state


