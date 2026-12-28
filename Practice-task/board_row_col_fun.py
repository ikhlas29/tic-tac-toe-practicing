import time

# board=[
#     ["-","-","-"],    [00,01,02]
#     ["-","-","-"],    [01,11,12]
#     ["-","-","-"]     [20,21,22]
# ]

#Validation
def make_move(board, sel_row, sel_col, symbol):
    move_successful=False
    if board[sel_row][sel_col]== "-":
        if (sel_row>=0 and sel_row<=2) and (sel_col>=0 and sel_col<=2):
            # User 1 make a move 
            board[sel_row][sel_col]=symbol
            move_successful=True
            print(f"{symbol} move: {sel_row}-{sel_col}")
    
    #To print the board
        for row in board:
          print(row)
    else:
        print(f"Unable to make the move at {sel_col} - {sel_row} with {symbol}")
    
    
    time.sleep(1)
    return move_successful


def is_board_filled(board, empty_position_symbol):
  return empty_position_symbol not in str(board)


