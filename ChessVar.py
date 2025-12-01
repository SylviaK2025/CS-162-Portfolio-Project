# Author: Kevin Sylvia
# GitHub Username: Zablatik
# Date: 03/16/2025
# Description: A program for a variant chess game, King of the Hill, that does not use check or check mate, but you win by capturing enemy king or by getting your king to the center for squares, the board will be represented by a list of lists.


class ChessVar:
    """A class that runs a chess game with variant rules, White still moves first and all pieces move as normal, lose condition on capture of king or gets to center 4 tiles."""

    def __init__(self):
        """Constructor for ChessVar class, Takes no parameters.Initializes board and initial pieces in correct places.All data members private."""
        self._board = [
            ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
            ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
            ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
        ]
        self._current_player = 'WHITE'
        self._game_state = 'UNFINISHED'
        self._central_squares = {"d4", "e4", "d5", "e5"}

    def get_game_state(self):
        """Determines what the game state is, either ‘Unfinished’, ‘WHITE_WON’, or ‘BLACK_WON’"""

        return self._game_state

    def get_board(self):
        """Returns the current state of the board"""

        return self._board

    def make_move(self, cur_pos, des_pos):
        """Moves the piece in the current position to the desired position, Throws an error if the move is invalid"""

        if self._game_state != "UNFINISHED":
            return False

        start_row, start_col = self.pos_to_index(cur_pos)
        end_row, end_col = self.pos_to_index(des_pos)
        piece = self._board[start_row][start_col]

        if (self._current_player == "WHITE" and piece.islower()) or (self._current_player == "BLACK" and piece.isupper()):
            return False

        if not self.legal_move(piece, start_row, start_col, end_row, end_col):
            return False

        self._board[end_row][end_col] = piece
        self._board[start_row][start_col] = ' '

        if piece.lower() == 'k' and des_pos in self._central_squares:
            self._game_state = "WHITE_WON" if piece.isupper() else "BLACK_WON"

        if self.check_king_captured():
            self._game_state = "WHITE_WON" if self._current_player == "WHITE" else "BLACK_WON"

        self._current_player = "BLACK" if self._current_player == "WHITE" else "WHITE"
        return True


    def legal_move(self, piece, start_row, start_col, end_row, end_col):
        """Checks to see if the movement is within the board and not on top of same teams piece"""

        if 0 <= end_row <= 7 and 0 <= end_col <=7:
            if self._board[end_row][end_col] == ' ' or self._board[end_row][end_col].isupper() != (self._current_player == "WHITE") and self._board[end_row][end_col].islower() != (self._current_player == "BLACK"):
                if piece.lower() == 'p':
                    return self.pawn_logic(start_row, start_col, end_row, end_col)

                elif piece.lower() == 'k':
                    return self.king_logic(start_row, start_col, end_row, end_col)

                elif piece.lower() == 'q':
                    return self.queen_logic(start_row, start_col, end_row, end_col)

                elif piece.lower() == 'r':
                    return self.rook_logic(start_row, start_col, end_row, end_col)

                elif piece.lower() == 'b':
                    return self.bishop_logic(start_row, start_col, end_row, end_col)

                elif piece.lower() == 'n':
                    return self.knight_logic(start_row, start_col, end_row, end_col)
            else:
                return False
        else:
            return False


    def pos_to_index(self, pos):
        """Translates board position into horizontal position and vertical position"""

        col, row = pos
        return 8 - int(row), ord(col) - ord('a')


    def rook_logic(self, start_row, start_col, end_row, end_col):
        """Defines how a rook can move on the board"""

        if start_row != end_row and start_col != end_col:
            return False

        if start_row == end_row:
            step = 1 if start_col < end_col else -1
            for col in range(start_col + step, end_col, step):
                if self._board[start_row][col] != ' ':
                    return False
        else:
            step = 1 if start_row < end_row else -1
            for row in range(start_row + step, end_row, step):
                if self._board[row][start_col] != ' ':
                    return False
        return True

    def bishop_logic(self, start_row, start_col, end_row, end_col):
        """Defines how a bishop can move on the board"""

        if abs(start_row - end_row) != abs(start_col - end_col):
            return False

        step_row = 1 if start_row < end_row else -1
        step_col = 1 if start_col < end_col else -1

        for i in range(1, abs(start_row - end_row)):
            if self._board[start_row + i * step_row][start_col + i * step_col] != ' ':
                return False
        return True

    def knight_logic(self, start_row, start_col, end_row, end_col):
        """Defines how a knight can move on the board"""

        if  abs(start_row - end_row) == 2 and abs(start_col - end_col) == 1 or abs(start_row - end_row) == 1 and abs(start_col - end_col) == 2:
            return True

    def queen_logic(self, start_row, start_col, end_row, end_col):
        """Defines how a queen can move on the board"""

        if self.rook_logic(start_row, start_col, end_row, end_col) or self.bishop_logic(start_row, start_col, end_row, end_col):
            return True

    def king_logic(self, start_row, start_col, end_row, end_col):
        """Defines how a king can move on the board"""

        if abs(end_row - start_row) <= 1 and abs(end_col - start_col) <= 1:
            return True

    def pawn_logic(self, start_row, start_col, end_row, end_col):
        """Defines how a pawn can move on the board"""

        direction = -1 if self._current_player == "WHITE" else 1
        beg_row = 6 if self._current_player == "WHITE" else 1

        if start_col == end_col:
            if abs(end_row - start_row) == 1 and self._board[end_row][end_col] == ' ':
                if end_row == start_row + direction:
                    return True
            if abs(end_row - start_row) == 2 and beg_row == start_row and self._board[end_row][end_col] == ' ' and self._board[start_row + direction][start_col] == ' ':
                return True
        elif abs(end_row - start_row) == 1 and abs(end_col - start_col) == 1 and self._board[end_row][end_col] != ' ':
            return True

    def check_king_captured(self):
        """Checks if a king has been captured."""
        found_white_king = False
        found_black_king = False
        for row in self._board:
            for piece in row:
                if piece == 'K':
                    found_white_king = True
                elif piece == 'k':
                    found_black_king = True
        return not (found_white_king and found_black_king)

def main():
    """Method for testing"""

    game = ChessVar()
    print(game.make_move('d2', 'd4'))
    print(game.make_move('g7', 'g5'))
    print(game.make_move('c1', 'g5'))
    print(game.make_move('e7', 'e6'))
    print(game.make_move('g5', 'd8'))
    for inner_list in game.get_board():
        print(inner_list)
    print(game.get_game_state())

    game2 = ChessVar()
    print(game2.make_move('b1', 'c3'))
    print(game2.make_move('a7', 'a4'))
    print(game2.make_move('a7', 'a5'))
    print(game2.make_move('c3', 'e4'))
    print(game2.make_move('a8', 'a6'))
    print(game2.make_move('e4', 'c5'))
    print(game2.make_move('a6', 'h6'))
    print(game2.make_move('c5', 'e6'))
    print(game2.make_move('h6', 'h2'))
    print(game2.make_move('e6', 'c7'))
    print(game2.make_move('h2', 'h1'))
    print(game2.make_move('c7', 'e8'))
    print(game2.make_move('h1', 'g1'))
    print(game2.make_move('e8', 'g6'))
    for inner_list in game2.get_board():
        print(inner_list)
    print(game2.get_game_state())

    game3 = ChessVar()
    print(game3.make_move('a1', 'a0'))
    print(game3.make_move('d1', 'e8'))
    print(game3.make_move('d1', 'd4'))
    print(game3.make_move('a2', 'a3'))
    print(game3.make_move('e7', 'e5'))
    print(game3.make_move('a3', 'a4'))
    print(game3.make_move('d8', 'f6'))
    print(game3.make_move('a4', 'a5'))
    print(game3.make_move('f6', 'f2'))
    print(game3.make_move('c2', 'b3'))
    print(game3.make_move('c2', 'c3'))
    print(game3.make_move('b7', 'b6'))
    print(game3.make_move('e2', 'e4'))
    print(game3.make_move('f2', 'e1'))
    for inner_list in game3.get_board():
        print(inner_list)
    print(game3.get_game_state())

    game4 = ChessVar()
    print(game4.make_move('e2', 'e4'))
    print(game4.make_move('d8', 'c8'))
    print(game4.make_move('d7', 'd5'))
    print(game4.make_move('e4', 'd5'))
    print(game4.make_move('h7', 'h5'))
    print(game4.make_move('e1', 'e2'))
    print(game4.make_move('g7', 'g5'))
    print(game4.make_move('e2', 'e3'))
    print(game4.make_move('f7', 'f5'))
    print(game4.make_move('e3', 'e4'))
    for inner_list in game4.get_board():
        print(inner_list)
    print(game4.get_game_state())

    game5 = ChessVar()
    print(game5.make_move('e2', 'e4'))
    print(game5.make_move('b7', 'b6'))
    print(game5.make_move('e4', 'e5'))
    print(game5.make_move('b6', 'b5'))
    print(game5.make_move('e5', 'e6'))
    print(game5.make_move('e7', 'e6'))
    #print(game5.make_move('', ''))
    #print(game5.make_move('', ''))
    #print(game5.make_move('', ''))
    #print(game5.make_move('', ''))
    for inner_list in game5.get_board():
        print(inner_list)
    print(game5.get_game_state())

if __name__ == "__main__":
    main()

