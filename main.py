import random
import os
from colorama import Fore,Style,init
init(autoreset=True)
board=[" " for _ in range(9)]
def clear_screen():
    os.system('cls' if os.name=="nt" else 'cleat')
#winning combinations
winnings=[
    [0,1,2],[3,4,5],[6,7,8],
    [0,3,6],[1,4,7],[2,5,8],
    [0,4,8],[2,4,6]
]
win=None#storing the winning position
#function-check_winner
def check_winner(player):
    global win#access it by all the function
    for combo in winnings:
        if all(board[i]==player for i in combo):
            win=combo
            return True
    return False
#check for a draw
def is_draw():
    return " " not in board
def color_cell(i,cell):
    if win and i in win:
        if cell=="X":
            return Fore.GREEN +Style.BRIGHT+"X"
        else:
            return Fore.RED+Style.BRIGHT+"O"
    if cell=="X":
        return Fore.CYAN+"X"#x color
    elif cell=="O":
        return Fore.MAGENTA+"O"
    else:
        return Fore.YELLOW+" "
#function to print the board
def print_board():
    print(Fore.MAGENTA+"\n TIC TAC TOE\n")
    for i in range(0,9,3):
        row=[color_cell(i+j,board[i+j]) for j in range(3)]
        print(" | ".join(row))
        if i<6:
            print(Fore.BLUE+"----+----+--")
#function-player move
def player_move():
    while True:
        try:
            move=int(input(Fore.YELLOW+"\nEnter your position(1-9):"))-1
            if board[move]==" ":
                board[move]="X"
                break
        except:
            print(Fore.RED+"Enter a Number Between 1 and 9")
#ai move
def ai_move():
    empty=[i for i,v in enumerate(board) if v==" "]
    board[random.choice(empty)]="O"
def play_game():
    global win
    while True:
        clear_screen()
        print_board()
        player_move()
        if check_winner("X"):
            clear_screen()
            print_board()
            print(Fore.GREEN+"You Win!!! 🥳🥳🥳")
            break
        elif check_winner("O"):
            clear_screen()
            print_board()
            print(Fore.RED+"AI Won!!! 🤖🤖🤖")
            break
        elif is_draw():
            clear_screen()
            print_board()
            print(Fore.YELLOW+"It's a tie!!! 😐😐😐 ")
            break
        else:
            print(Fore.BLUE+"Something Went Wrong")
play_game()
