import tkinter as tk
from game import Game2048
from config import CELL_COLORS, BG_COLOR, FONT, SIZE

class GameUI(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=BG_COLOR)
        self.master = master
        self.game = Game2048()
        self.cells = []
        self.create_grid()
        self.score_label = tk.Label(self, text=f"Score: {self.game.score}", font=("Verdana", 16, "bold"), bg=BG_COLOR)
        self.score_label.grid(row=SIZE, column=0, columnspan=2, pady=(10, 0))
        self.max_label = tk.Label(self, text=f"Max Tile: {self.get_max_tile()}", font=("Verdana", 16, "bold"), bg=BG_COLOR)
        self.max_label.grid(row=SIZE, column=2, columnspan=2, pady=(10, 0))
        self.update_ui()
        self.bind_keys()

    def create_grid(self):
        for r in range(SIZE):
            row = []
            for c in range(SIZE):
                label = tk.Label(self, text="", width=4, height=2, font=FONT, bg=CELL_COLORS[0])
                label.grid(row=r, column=c, padx=5, pady=5)
                row.append(label)
            self.cells.append(row)

    def update_ui(self):
        for r in range(SIZE):
            for c in range(SIZE):
                value = self.game.board[r][c]
                label = self.cells[r][c]
                label.config(text=str(value) if value else "", bg=CELL_COLORS.get(value, "#3c3a32"))
        self.score_label.config(text=f"Score: {self.game.score}")
        self.max_label.config(text=f"Max Tile: {self.get_max_tile()}")

    def get_max_tile(self):
        return max(max(row) for row in self.game.board)

    def bind_keys(self):
        self.master.bind("<Left>", lambda e: self.key_pressed(0))
        self.master.bind("<Down>", lambda e: self.key_pressed(1))
        self.master.bind("<Right>", lambda e: self.key_pressed(2))
        self.master.bind("<Up>", lambda e: self.key_pressed(3))

    def key_pressed(self, direction):
        moved = self.game.move(direction)
        if moved:
            self.update_ui()
        if not self.game.can_move():
            self.show_game_over()

    def show_game_over(self):
        over = tk.Toplevel(self)
        over.title("Game Over")
        tk.Label(over, text="Game Over!", font=("Verdana", 30, "bold")).pack(padx=20, pady=20)
        tk.Label(over, text=f"Score: {self.game.score}", font=("Verdana", 20)).pack(pady=10)
        tk.Button(over, text="New Game", command=lambda: [self.new_game(), over.destroy()]).pack(pady=10)

    def new_game(self):
        self.game = Game2048()
        self.update_ui()
