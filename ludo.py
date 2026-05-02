import random
import tkinter as tk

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

    def has_moves(self, roll):
        for piece in self.pieces:
            if piece.position == -1 and roll == 6:
                return True
            elif piece.position >= 0 and piece.position < 56:
                return True
        return False

class LudoGame:
    def __init__(self):
        self.players = [
            Player("Red", 0),
            Player("Blue", 13),
            Player("Green", 26),
            Player("Yellow", 39)
        ]
        self.current_player = 0
        self.board = [[] for _ in range(52)]  # Board with lists for stacking

        # GUI
        self.root = tk.Tk()
        self.root.title("Ludo Game")
        self.canvas = tk.Canvas(self.root, width=500, height=500, bg='white')
        self.canvas.pack()
        self.positions = self.define_positions()
        self.draw_board()
        self.piece_items = {}
        self.current_turn = 0

    def define_positions(self):
        positions = {}
        # Red: bottom 0-12
        for i in range(13):
            x = 250 - 20*6 + i*20
            y = 450
            positions[i] = (x, y)
        # Blue: left 13-25
        for i in range(13):
            x = 50
            y = 250 + 20*6 - i*20
            positions[13 + i] = (x, y)
        # Green: top 26-38
        for i in range(13):
            x = 250 - 20*6 + i*20
            y = 50
            positions[26 + i] = (x, y)
        # Yellow: right 39-51
        for i in range(13):
            x = 450
            y = 250 + 20*6 - i*20
            positions[39 + i] = (x, y)
        return positions

    def draw_board(self):
        for pos, (x, y) in self.positions.items():
            color = 'lightgray'
            if pos in [0, 13, 26, 39]:
                color = ['red', 'blue', 'green', 'yellow'][[0,13,26,39].index(pos)]
            self.canvas.create_rectangle(x-10, y-10, x+10, y+10, fill=color, outline='black')

    def update_pieces(self):
        for player in self.players:
            for piece in player.pieces:
                if piece in self.piece_items:
                    if piece.position >= 52 or piece.position == -1:
                        self.canvas.delete(self.piece_items[piece])
                        del self.piece_items[piece]
                    else:
                        x, y = self.positions[piece.position]
                        self.canvas.coords(self.piece_items[piece], x-5, y-5, x+5, y+5)
                elif piece.position >= 0 and piece.position < 52:
                    x, y = self.positions[piece.position]
                    item = self.canvas.create_oval(x-5, y-5, x+5, y+5, fill=player.color.lower())
                    self.piece_items[piece] = item

    def roll_die(self):
        return random.randint(1, 6)

    def move_piece(self, player, piece_index, roll):
        piece = player.pieces[piece_index]
        if piece.position == -1:
            if roll == 6:
                piece.position = player.start_pos
                self.board[player.start_pos].append(piece)
                print(f"{player.color} brought out a piece to position {player.start_pos}")
            else:
                print("Can't move piece from home without rolling 6")
                return False
        else:
            new_pos = piece.position + roll
            if new_pos >= 52:
                piece.position = 56  # finished
                player.finished_pieces += 1
                if piece.position < 52:
                    self.board[piece.position].remove(piece)
                print(f"{player.color} finished a piece!")
            else:
                # Capture opponents
                captured = []
                for p in self.board[new_pos][:]:
                    if p.color != player.color:
                        p.position = -1
                        self.board[new_pos].remove(p)
                        captured.append(p)
                if captured:
                    print(f"{player.color} captured opponent's piece(s)!")
                if piece.position < 52:
                    self.board[piece.position].remove(piece)
                piece.position = new_pos
                self.board[new_pos].append(piece)
                print(f"{player.color} moved piece to position {new_pos}")
        self.update_pieces()
        return True

    def play_turn(self, player):
        roll = self.roll_die()
        print(f"{player.color}'s turn. Rolled: {roll}")
        if not player.has_moves(roll):
            print("No moves available")
            return False
        # Auto-move first available piece
        for i, piece in enumerate(player.pieces):
            if (piece.position == -1 and roll == 6) or (piece.position >= 0 and piece.position < 56):
                if self.move_piece(player, i, roll):
                    break
        if roll == 6:
            return True  # Extra turn
        return False

    def check_win(self, player):
        return player.finished_pieces == 4

    def play_next_turn(self):
        if self.current_turn > 1000:
            print("Game stopped after 1000 turns")
            return
        player = self.players[self.current_player]
        extra_turn = self.play_turn(player)
        self.root.update()
        self.current_turn += 1
        if self.check_win(player):
            print(f"{player.color} wins!")
            return
        if not extra_turn:
            self.current_player = (self.current_player + 1) % 4
        self.root.after(1000, self.play_next_turn)

    def play_game(self):
        self.play_next_turn()
        self.root.mainloop()

if __name__ == "__main__":
    game = LudoGame()
    game.play_game()