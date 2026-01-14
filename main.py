import tkinter as tk
from ui import GameUI

root = tk.Tk()
root.title("2048")
game = GameUI(root)
game.pack(padx=10, pady=10)
root.mainloop()
