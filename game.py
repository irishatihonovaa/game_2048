import random
from config import SIZE

class Game2048:
    def __init__(self):
        self.score = 0
        self.board = [[0] * SIZE for _ in range(SIZE)]
        self.add_tile()
        self.add_tile()

    def add_tile(self):
        empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if self.board[r][c] == 0]
        if empty:
            r, c = random.choice(empty)
            self.board[r][c] = random.choice([2, 4])

    def compress(self, row):
        new_row = [x for x in row if x != 0]
        new_row += [0] * (SIZE - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(SIZE - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0
        return row

    def move_left(self):
        moved = False
        new_board = []
        for row in self.board:
            compressed = self.compress(row)
            merged = self.merge(compressed)
            final = self.compress(merged)
            if final != row:
                moved = True
            new_board.append(final)
        if moved:
            self.board = new_board
            self.add_tile()
        return moved

    def rotate(self):
        self.board = [list(row) for row in zip(*self.board[::-1])]

    def move(self, direction):
        for _ in range(direction):
            self.rotate()
        moved = self.move_left()
        for _ in range((4 - direction) % 4):
            self.rotate()
        return moved

    def can_move(self):
        for r in range(SIZE):
            for c in range(SIZE):
                if self.board[r][c] == 0:
                    return True
        for r in range(SIZE):
            for c in range(SIZE - 1):
                if self.board[r][c] == self.board[r][c + 1]:
                    return True
        for c in range(SIZE):
            for r in range(SIZE - 1):
                if self.board[r][c] == self.board[r + 1][c]:
                    return True
        return False
