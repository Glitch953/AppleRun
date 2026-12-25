import time
import tkinter as tk

from engine import HEIGHT, WIDTH, Game

CELL = 28
KEYS = {"Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0),
        "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}
APPLE_DELAY = 0.08      # seconds, so holding a key isn't teleporting


class App:
    def __init__(self, root):
        self.root = root
        self.best = 0
        self.job = None
        root.title("Apple Run")
        root.resizable(False, False)
        self.status = tk.Label(root, bg="#14151a", fg="white", pady=6,
                               font=("Segoe UI", 11, "bold"))
        self.status.pack(fill="x")
        self.canvas = tk.Canvas(root, width=WIDTH * CELL, height=HEIGHT * CELL,
                                bg="#1e1f26", highlightthickness=0)
        self.canvas.pack()
        root.bind("<KeyPress>", self.key)
        self.restart()

    def restart(self):
        if self.job:
            self.root.after_cancel(self.job)
        self.game = Game()
        self.started = False
        self.seconds = self.moved_at = 0
        self.job = None
        self.draw()

    def key(self, event):
        name = event.keysym if len(event.keysym) > 1 else event.keysym.lower()
        if name == "space":
            self.restart()
        elif name in KEYS and not self.game.over:
            now = time.monotonic()
            if now - self.moved_at >= APPLE_DELAY:
                self.moved_at = now
                self.game.move_apple(*KEYS[name])
            if not self.started:        # the chase begins on the first key
                self.started = True
                self.begin = now
                self.tick()
            self.draw()

    def tick(self):
        self.game.step()
        self.seconds = int(time.monotonic() - self.begin)
        if self.game.over:
            self.best = max(self.best, self.seconds)
            self.job = None
        else:
            self.job = self.root.after(self.game.delay(), self.tick)
        self.draw()

    def square(self, cell, color, shape="rectangle"):
        x, y = cell[0] * CELL, cell[1] * CELL
        create = getattr(self.canvas, "create_" + shape)
        create(x + 2, y + 2, x + CELL - 2, y + CELL - 2, fill=color, outline="")

    def draw(self):
        self.canvas.delete("all")
        for number, cell in enumerate(self.game.snake):
            self.square(cell, "#b7efc5" if number == 0 else "#2dc653")
        self.square(self.game.apple, "#e63946", "oval")
        self.status.config(text=f"Survived {self.seconds}s   Best {self.best}s")
        message = ""
        if self.game.won:
            message = "You trapped the snake! YOU WIN\nSpace to play again"
        elif self.game.over:
            message = "Eaten!\nSpace to play again"
        elif not self.started:
            message = "You are the apple.\nMove with arrows or WASD to start"
        if message:
            self.canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2,
                                    text=message, fill="white", justify="center",
                                    font=("Segoe UI", 16, "bold"))


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
