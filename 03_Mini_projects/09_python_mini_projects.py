"""MINI PROJECT NO 1. (GAME)"""

"""NUMBER GUESING GAME """

# import random

# target_num = random.randint(1000)
# while True:
#     user_num = input("Guess the number or quit(A): ")
#     if(user_num == "A"):
#         break
#     user_num = int(user_num)
#     if (user_num == target_num):
#         print("YOU GUESS  THE CORRECT NUMBER!")
#         break
#     elif(user_num<target_num):
#         print("number is too small,try again")
#     else: 
#         print("the number is too big try again\n")
# print("DO YOU WANT TO KNOW WHAT WAS THE NUMBER ? YES/NO")
# know = input("")
# if (know == "yes"):
#     print(target_num)
# else:
#     print("----GAME OVER----")


"""MINI PROJECT NO 2.  RANDOM PASSWORD GENERATOR"""
# import random
# import string
# pass_len = 12
# charvalues = string.ascii_letters + string.digits + string.punctuation

# password = ""
# for i in range(pass_len):
#     password += random.choice(charvalues)
# print("Your password is => ",password)

"""MINI PROJECT NO.02 MAD LIBS GAME"""
# def mad_libs():
#     print("LET'S PLAY MAD LIBS:")
#     noun = input("Enter a noun : ")
#     verb = input("Enter a verb: ")
#     adjective = input("Enter the adjective: ")
#     adverb = input("Enter a adverb: ")
#     story = f"Today i saw a {adjective} {noun} {verb} very {adverb} down the street."
#     print(story)
# mad_libs()

# """01."""
# a = [1,2,3,4,5]
# b = a
# b[0] = 10
# print(a)

"""TIC TAC TOE GAME"""

# def print_board(board):
#     print("\n")
#     print(f"{board[0]} | {board[1]} | {board[2]}")
#     print("--+---+--")
#     print(f"{board[3]} | {board[4]} | {board[5]}")
#     print("--+---+--")
#     print(f"{board[6]} | {board[7]} | {board[8]}")
#     print("\n")

# def check_win(board, player):
#     win_cond = [
#         [0,1,2], [3,4,5], [6,7,8],  # rows
#         [0,3,6], [1,4,7], [2,5,8],  # columns
#         [0,4,8], [2,4,6]            # diagonals
#     ]
#     for cond in win_cond:
#         if board[cond[0]] == board[cond[1]] == board[cond[2]] == player:
#             return True
#     return False

# def is_draw(board):
#     return " " not in board

# def play_game():
#     board = [" " for _ in range(9)]
#     current_player = "X"

#     print("Tic Tac Toe Game - Player X and O\n")
#     print_board([str(i+1) for i in range(9)])

#     while True:
#         print_board(board)
#         try:
#             move = int(input(f"Player {current_player}, enter your move (1-9): ")) - 1
#             if board[move] != " ":
#                 print("Cell already taken. Try again.")
#                 continue
#         except (ValueError, IndexError):
#             print("Invalid move. Enter number from 1 to 9.")
#             continue

#         board[move] = current_player

#         if check_win(board, current_player):
#             print_board(board)
#             print(f" Player {current_player} wins!")
#             break
#         elif is_draw(board):
#             print_board(board)
#             print("It's a draw!")
#             break

#         current_player = "O" if current_player == "X" else "X"

# play_game()

"""COLOURED OUTPUT IN PYTHON"""

# from colorama import Fore
# print(Fore.BLUE ,"HELLO!",end = " ")
# print(Fore.RED ,"MY",end = " ")
# print(Fore.GREEN ,"NAME",end = " ")
# print(Fore.YELLOW ,"IS",end = " ")
# print(Fore.CYAN ,"CHANDAN",end = " ")
# print(Fore.LIGHTMAGENTA_EX ,"BISHT",end = " ")

"""Squar root of a number"""
# import math as m
# n = int(input("Enter the number: "))
# print(f"Square of {n} is",m.sqrt(n))

"""Generate a random number in a given range"""
# import random 
# n = random.randint(1,10)
# print(n)

"""Print all the prime numbers in the given interval"""

# lower = int(input("Enter the lower range: "))
# upper = int(input("Enter the upper range: "))

# for num in range(lower,upper+1):
#     if(num>1):
#         for i in range(2,num):
#             if num%i==0:
#                 break
#         else:
#             print(num)



     