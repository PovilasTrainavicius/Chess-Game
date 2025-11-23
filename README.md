
# Chess Game

Welcome to the Chess Game! This application allows you to simulate a game of chess by placing one white and all possible black pieces on a chessboard. 

In this version you can choose between a white Pawn and a white Rook as your main chess piece and determine potential captures of black chess pieces based on their movements.

## Features

- **Player Interaction**: prompts users for their names, piece choices, and placement of chess pieces.
- **Input Validation**: ensures that chess pieces are placed on valid squares and that the correct piece type is used.
- **Capture Detection**: determines which black pieces can be attacked by the chosen white piece.
- **Replay and Quit Option**: allows users to play multiple rounds without restarting the program and quit immediatly whenever the user wants.


## Getting Started

Prerequisites

**Python 3.x installed on your machine.**

## How to run

- Clone the repository or download the ```M1S1_Chess.py``` file.
- Open a terminal or command prompt.
- Navigate to the directory where the ```M1S1_Chess.py``` file is located.
- Run the following command:
```bash 
 python M1S1_Chess.py
```
- Follow the prompts to play the game.

## Gameplay Instructions

- Enter your player name when prompted.
- Choose your main chess piece (Pawn or Rook).
- Place your white chess piece by entering its position (e.g., pawn d4).
- Choose and place black chess pieces (e.g., knight d5 or king a1).
- Once all wanted pieces are placed or all chessboard are full, the game will check which black pieces can be captured based on your white piece's position.
- You will be given an option to play again or exit the game.

## Functions Overview

- ```chess_position(position)```: 
Validates the chessboard position format.

- ```get_player_name()```: 
Prompts for and formats the player's name.

- ```choose_main_char(player_name)```: 
Allows the player to choose a main character (Pawn or Rook).

- ```white_chess_position(white_piece, player_name)```:
Allows the player to place the white chess piece.

- ```black_chess_position(white_chess, player_name)```:
Allows the player to place black chess pieces on the board.

- ```pawn_attack(w_chess_pos, b_chess_pos)```:
Determines which black pieces can be attacked by a white pawn.

- ```rook_attack(w_chess_pos, b_chess_pos)```: 
Determines which black pieces can be attacked by a white rook.

- ```check_attacks(user_input, white_chess, black_chess):```
Checks for possible captures based on the type of white chess piece.

- ```check_who_captured(can_take)```: 
Prints the black pieces that can be captured.

- ```start_again(player_name)```: 
Prompts the player to decide whether to play again.

- ```main(player_name)```: 
The main function to run the chess game.
