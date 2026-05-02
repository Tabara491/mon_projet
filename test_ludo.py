import random

class Piece:
    def __init__(self, color):
        self.color = color
        self.position = -1  # -1: home, 0-51: board, 56: finished

class Player:
    def __init__(self, color, start_pos):
        self.color = color
        self.start_pos = start_pos
        self.pieces = [Piece(color) for _ in range(4)]
        self.finished_pieces = 0

def has_moves(player, roll):
    for piece in player.pieces:
        if piece.position == -1 and roll == 6:
            return True
        elif piece.position >= 0 and piece.position < 56:
            return True
    return False

def move_piece(player, piece_index, roll, board):
    piece = player.pieces[piece_index]
    if piece.position == -1:
        if roll == 6:
            piece.position = player.start_pos
            board[player.start_pos].append(piece)
            return True
        else:
            return False
    else:
        new_pos = piece.position + roll
        if new_pos >= 52:
            piece.position = 56  # finished
            player.finished_pieces += 1
            if piece.position < 52:
                board[piece.position].remove(piece)
            return True
        else:
            # Capture opponents
            for p in board[new_pos][:]:
                if p.color != player.color:
                    p.position = -1
                    board[new_pos].remove(p)
            if piece.position < 52:
                board[piece.position].remove(piece)
            piece.position = new_pos
            board[new_pos].append(piece)
            return True

def check_win(player):
    return player.finished_pieces == 4

def roll_die():
    return random.randint(1, 6)

# Test functions
def test_roll_die():
    result = roll_die()
    assert 1 <= result <= 6
    print("test_roll_die passed")

def test_has_moves():
    player = Player("Red", 0)
    assert has_moves(player, 6) == True
    assert has_moves(player, 1) == False
    player.pieces[0].position = 0
    assert has_moves(player, 1) == True
    print("test_has_moves passed")

def test_move_piece():
    board = [[] for _ in range(52)]
    player = Player("Red", 0)
    # Bring out
    assert move_piece(player, 0, 6, board) == True
    assert player.pieces[0].position == 0
    assert player.pieces[0] in board[0]
    # Move
    assert move_piece(player, 0, 5, board) == True
    assert player.pieces[0].position == 5
    assert player.pieces[0] in board[5]
    print("test_move_piece passed")

def test_check_win():
    player = Player("Red", 0)
    assert check_win(player) == False
    player.finished_pieces = 4
    assert check_win(player) == True
    print("test_check_win passed")

if __name__ == "__main__":
    test_roll_die()
    test_has_moves()
    test_move_piece()
    test_check_win()
    print("All tests passed!")