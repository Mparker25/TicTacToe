def check_winner(board):
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] != 0:
            return row[0]
    
    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != 0:
            return board[0][col]
    
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != 0:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != 0:
        return board[0][2]
    
    return False

def print_board(board):
    for row in board:
        print(row)
    print()

def is_complete(board):
    winner = check_winner(board)
    if winner:
        return True
    # Check if board is full (no empty spaces)
    for row in board:
        if 0 in row:
            return False
    return True

def board_to_tuple(board):
    # Convert 2D list to tuple for hashing
    return tuple(tuple(row) for row in board)

def play_all_games(board, current_player, completed_states):
    if is_complete(board):
        completed_states.add(board_to_tuple(board))
        return
    
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                board[i][j] = current_player
                next_player = 'o' if current_player == 'x' else 'x'
                play_all_games(board, next_player, completed_states)
                board[i][j] = 0

def count_valid_games():
    completed_states = set()
    initial_board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    play_all_games(initial_board, 'x', completed_states)
    return len(completed_states)

if __name__ == "__main__":
    result = count_valid_games()
    print(f"Number of possible valid, completed game states: {result}")