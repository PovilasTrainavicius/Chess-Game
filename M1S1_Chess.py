def chess_position(position):
    """
    Check if the given position is a valid chessboard position.

    Returns:
    bool: True if the position is valid, False otherwise.
    """
    if len(position) != 2:
        return False
    letter, number = position[0], position[1]
    return letter in "abcdefgh" and number in "12345678"


def get_player_name():
    """
    Prompt the user to enter a player's name and format it in title case.

    Returns:
    str: The player's name formatted in title case.
    """
    player_name = input("Enter your player name: ").title()
    while player_name == "":
        print("\nDon't be shy! Share your name and let's get this game started.")
        player_name = input("Enter your player name: ").title()
        print(f"Game on, {player_name}! Let's make some strategic moves!")
    return player_name


def choose_main_char(player_name):
    """
    Prompt the player to choose a main character between a Pawn and a Rook.

    Returns:
    str: The chosen chess piece, either "pawn" or "rook".
    """
    print(f"\nChoose white chess piece {player_name}. Pawn or rook: ", end="")
    while True:
        chosen_char = input().lower()
        if chosen_char in ["pawn", "rook"]:
            print(f"You chose white {chosen_char}! Let's start!\n")
            return chosen_char
        elif chosen_char == "quit":
            print(f"Goodbye {player_name}! See you next time.\n")
            quit()
        else:
            print("You need to choose a white chess piece... Pawn/Rook?: ", end="")


def white_chess_position(white_piece, player_name):
    """
    Allow the player to place a white chess piece on the chessboard.

    Returns:
    tuple: A tuple containing the position of the white chess piece.
    """
    white_chess = None
    while white_chess is None:
        user_input = (
            input(f"Place white {white_piece} chess piece (e.g., {white_piece} d4): ")
            .strip()
            .lower()
        )
        if user_input == "quit":
            print(f"Goodbye {player_name}! See you next time.\n")
            quit()
        try:
            piece, number = user_input.split()
            if piece != white_piece:
                print(
                    f"You must place the chosen white chess piece!\nChosen white chess piece: {white_piece} not {piece}.\n"
                )
            elif not chess_position(number):
                print(
                    f"Please enter white {white_piece} chess piece coordinates in the correct format (e.g., {white_piece} d4)."
                )
            else:
                white_chess = piece, number
                print(f"White {piece} chess piece added at {number}\n")
        except ValueError:
            print(
                "Invalid input! Please check the name of the white chess piece or coordinates."
            )
    return white_chess


def black_chess_pos_limit(white_chess, black_chess, player_name):
    """
    Checks if the chessboard is full and prompts the user to either see the answer or exit the game.

    Returns:
    tuple: A tuple containing the lists of white and black chess pieces
           if the user want see the answer.
    """
    if len(black_chess) == 16:
        while True:
            user_input = (
                input(
                    "\nChessboard is full!!! Do you want to see the answer?\nYes = answer / No = exit the game: "
                )
                .strip()
                .lower()
            )
            if user_input == "yes":
                return white_chess, black_chess
            elif user_input == "no":
                print(f"Goodbye {player_name}! See you next time.\n")
                quit()
            else:
                print("Choose wisely... Yes to continue or No to exit the game: ")


def black_chess_position(white_chess, player_name):
    """
    Allow the player to place a black chess pieces on the chessboard.

    Returns:
    tuple: A list of tuples for the black chess pieces, each with its type and position.
    """
    black_chess = []
    chess_list = ["pawn", "rook", "knight", "bishop", "queen", "king"]
    print(f"Choose black chess piece: {', '.join(chess_list).title()}")
    chess_count = [0, 0, 0, 0, 0, 0]
    while len(black_chess) < 16:
        user_input = (
            input(
                "\nPlace black pawn/rook chess piece (e.g., pawn d4) and enter 'done' when finished: "
            )
            .strip()
            .lower()
        )
        if user_input == "quit":
            print(f"Goodbye {player_name}! See you next time.\n")
            quit()
        if user_input == "done":
            if len(black_chess) == 0:
                print("You need to add at least one black chess piece")
            else:
                print("Checking the answer.Please wait...")
                return black_chess
        else:
            try:
                piece, number = user_input.split()
                if piece not in chess_list:
                    print(
                        "This black chess piece is not in a list. Please choose right black chess piece."
                    )
                elif number == white_chess[1]:
                    print(
                        f"There is a white {white_chess[0]} chess piece at this place. Choose other coordinates."
                    )
                elif not chess_position(number):
                    print(
                        f"Please write black {piece} chess piece coordinates in the correct format (e.g., {piece} d4)."
                    )
                elif number in [coord for _, coord in black_chess]:
                    print(
                        f"These coordinates ({number.title()}) are already taken!\nChoose other coordinates."
                    )
                else:
                    chess_index = chess_list.index(piece)
                    chess_limits = [8, 2, 2, 2, 1, 1]
                    if chess_count[chess_index] < chess_limits[chess_index]:
                        black_chess.append((piece, number))
                        chess_count[chess_index] += 1
                        print(f"Black {piece} chess piece added at {number}.")
                    else:
                        print(
                            f"You cannot add more than {chess_limits[chess_index]} {piece}(s)."
                        )
            except ValueError:
                print(
                    "Invalid input! Please check the name of the black chess piece or coordinates."
                )
        black_chess_pos_limit(white_chess, black_chess, player_name)
    return black_chess


def pawn_attack(w_chess_pos, b_chess_pos):
    """
    Determine which black chess pieces can be attacked by a white pawn.

    Returns:
    list: A list of tuples containing the black pieces that can be attacked by
          the white pawn.
    """
    can_take = []
    w_letter, w_number = w_chess_pos[1][0], w_chess_pos[1][1]
    for b_piece, b_pos in b_chess_pos:
        b_letter, b_number = b_pos[0], b_pos[1]
        if (
            abs(ord(w_letter) - ord(b_letter)) == 1
            and int(b_number) - int(w_number) == 1
        ):
            can_take.append((b_piece, b_pos))
    return can_take


def rook_attack(w_chess_pos, b_chess_pos):
    """
    Determine which black chess pieces can be attacked by a white rook.

    Returns:
    list: A list of tuples containing the black pieces that can be attacked by
          the white rook.
    """
    can_take = []
    w_letter, w_number = w_chess_pos[1][0], w_chess_pos[1][1]
    for b_piece, b_pos in b_chess_pos:
        b_letter, b_number = b_pos[0], b_pos[1]
        if w_letter == b_letter or w_number == b_number:
            can_take.append((b_piece, b_pos))
    return can_take


def check_attacks(user_input, white_chess, black_chess):
    """
    Check for possible captures based on the type of white chess piece.

    Returns:
    list: A list of tuples containing the black pieces
          that can be attacked by the white chess piece.
    """
    if user_input == "pawn":
        return pawn_attack(white_chess, black_chess)
    else:
        return rook_attack(white_chess, black_chess)


def check_who_captured(can_take):
    """
    Print the black chess pieces that can be captured by a white chess piece.

    Returns:
    None
    """
    if can_take:
        answer = ", ".join(
            f"{piece} {position}" for piece, position in can_take
        ).title()
        print(f"\nCan take these black chess piece(s): {answer}")
    else:
        print("\nWhite chess piece can't take any of black chess pieces")


def start_again(player_name):
    """
    Prompt the player to decide whether to play again.

    Returns:
    None
    """
    while True:
        user_input = (
            input(f"\nDo you want to play again {player_name}? Yes/No: ")
            .strip()
            .lower()
        )
        if user_input == "yes":
            print(
                f"Okey, let's start again {player_name}. If you want to quit the game write 'quit'."
            )
            main(player_name)
        elif user_input == "no":
            print(f"\nThanks for playing {player_name}. See you next time!\n")
            quit()
        else:
            print(f"Sorry {player_name}, but you need to choose... Yes/No?\n")


def main(player_name=None):
    """
    The main function to run the chess game.

    Returns:
    None
    """
    if player_name is None:
        print("\nWelcome to Chess game!")
        player_name = get_player_name()

    user_input = choose_main_char(player_name)
    white_chess = white_chess_position(user_input, player_name)
    black_chess = black_chess_position(white_chess, player_name)
    captured = check_attacks(user_input, white_chess, black_chess)
    check_who_captured(captured)
    start_again(player_name)


if __name__ == "__main__":
    main()
