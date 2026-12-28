#Decleration

import board_row_col_fun

empty_symbol="-"


board=[
    [empty_symbol,empty_symbol,empty_symbol],
    [empty_symbol,empty_symbol,empty_symbol],
    [empty_symbol,empty_symbol,empty_symbol]
]


all_move_pos=["00","01","02","10","11","12","20","21","22"]
#Input
user1_symbol="X"
bot_symbol="O"
user_inp=["00","11","12","01","20"]
bot_inp=["02","22","10","21"]

user_move_indx=0
bot_move_indx=0

is_player_move=True

#process
for index in range(0,len(user_inp)):
    #user makes move
    try: 
      if is_player_move:
         board_row_col_fun.make_move(board=board, 
                                     sel_row=int(user_inp[index][0]),
                                     sel_col=int(user_inp[index][1]),
                                     symbol=user1_symbol)
         
         is_player_move=False 

    #bot makes move  
      if not is_player_move:
         is_move_successfully_made=False
         while not is_move_successfully_made:
            is_move_successfully_made= board_row_col_fun.make_move(board=board,
                                                                   sel_row=int(bot_inp[index][0]),
                                                                   sel_col=int(bot_inp[index][1]),
                                                                   symbol=bot_symbol)
      
            if not is_move_successfully_made:
               pass
            else:
               is_player_move=True


      print(board_row_col_fun.is_board_filled(board, empty_symbol))  
            
    except IndexError:
       print("\nBoard already filled!")
         





