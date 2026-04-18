from utilities import generate_piece, print_board

DEV_MODE = False

def get_move():
    valid_moves = ['w','a','s','d','q']
    while True:
        user_move = input().strip().lower()
        if user_move in valid_moves:
            return user_move

def merge_right(game_board):
    for i, rows in enumerate(game_board):
        good_row = [num for num in rows if num != 0]
        merged = set()
        for j in range(len(good_row)-1, 0, -1):
            if good_row[j] == good_row[j-1] and j not in merged:
                good_row[j-1] = 0
                good_row[j] = good_row[j] * 2
                merged.add(j)
        good_row = [num for num in good_row if num != 0]
        while len(good_row) != 4:
            good_row.insert(0, 0)
        game_board[i] = good_row
    return game_board

def merge_left(game_board):
    for i, rows in enumerate(game_board):
        good_row = [num for num in rows if num != 0]
        merged = set()
        for j in range(len(good_row)-1):
            if good_row[j] == good_row[j+1] and j not in merged:
                good_row[j] = good_row[j] * 2
                good_row[j+1] = 0
                merged.add(j)
        good_row = [num for num in good_row if num != 0]
        while len(good_row) != 4:
            good_row.append(0)
        game_board[i] = good_row
    return game_board

def move_s(game_board):
    game_board = [list(row) for row in zip(*game_board)]
    game_board = merge_right(game_board)
    game_board = [list(row) for row in zip(*game_board)]
    return game_board

def move_a(game_board):
    return merge_left(game_board)

def move_d(game_board):
    return merge_right(game_board)

def move_w(game_board):
    game_board = [list(row) for row in zip(*game_board)]
    game_board = merge_left(game_board)
    game_board = [list(row) for row in zip(*game_board)]
    return game_board

def game_over(game_board: [[int,],]) -> bool:
    """
    Query the provided board's game state.
    """
    for row in game_board:
        if 2048 in row:
            return True

    for row in game_board:
        if 0 in row:
            return False

    # Board is full — check for any valid adjacent merges
    for i, row in enumerate(game_board):
        for j, num in enumerate(row):
            if j < 3 and num == game_board[i][j+1]:
                return False
            if i < 3 and num == game_board[i+1][j]:
                return False

    return True

def main(game_board: [[int,],]) -> [[int,],]:
    """
    2048 main function, runs a game of 2048 in the console.
    """
    # Place two initial pieces before the game loop
    if DEV_MODE:
        for _ in range(2):
            while True:
                place_piece = generate_piece(game_board, DEV_MODE)
                row = place_piece['row']
                col = place_piece['column']
                val = place_piece['value']
                if game_board[row][col] == 0:
                    game_board[row][col] = val
                    break
                print('Cell already full, pick another spot.')
    else:
        for _ in range(2):
            place_piece = generate_piece(game_board)
            row = place_piece['row']
            col = place_piece['column']
            val = place_piece['value']
            game_board[row][col] = val

    while not game_over(game_board):
        print_board(game_board)

        user_move = get_move()

        if user_move == 'q':
            print('Goodbye')
            break
        elif user_move == 'w':
            game_board = move_w(game_board)
        elif user_move == 'a':
            game_board = move_a(game_board)
        elif user_move == 's':
            game_board = move_s(game_board)
        elif user_move == 'd':
            game_board = move_d(game_board)

        # Place a new piece after each valid move
        if DEV_MODE:
            while True:
                place_piece = generate_piece(game_board, DEV_MODE)
                row = place_piece['row']
                col = place_piece['column']
                val = place_piece['value']
                if game_board[row][col] == 0:
                    game_board[row][col] = val
                    break
                print('Cell already full, pick another spot.')
        else:
            place_piece = generate_piece(game_board)
            row = place_piece['row']
            col = place_piece['column']
            val = place_piece['value']
            game_board[row][col] = val

    return game_board

if __name__ == "__main__":
    main([[0, 0, 0, 0],
          [0, 0, 0, 0],
          [0, 0, 0, 0],
          [0, 0, 0, 0]])