import random
from collections import deque

WIDTH, HEIGHT = 24, 18
DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
GROW_EVERY = 6          # the snake gets longer every 6 steps


class Game:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.snake = deque([(2, 2), (1, 2), (0, 2)])    # head first
        self.apple = (WIDTH - 5, HEIGHT - 5)
        self.steps = 0
        self.over = False
        self.won = False

    def inside(self, cell):
        x, y = cell
        return 0 <= x < WIDTH and 0 <= y < HEIGHT

    def neighbors(self, cell):
        x, y = cell
        return [(x + dx, y + dy) for dx, dy in DIRECTIONS
                if self.inside((x + dx, y + dy))]

    def delay(self):
        """Milliseconds between snake steps: it speeds up over time."""
        return max(90, 260 - self.steps // 2)

    def move_apple(self, dx, dy):
        target = (self.apple[0] + dx, self.apple[1] + dy)
        if not self.over and self.inside(target) and target not in self.snake:
            self.apple = target

    def next_cell(self):
        """First step of the shortest path to the apple (breadth first)."""
        head = self.snake[0]
        blocked = set(list(self.snake)[:-1])    # the tail will move away
        free = [c for c in self.neighbors(head) if c not in blocked]
        queue = deque((c, c) for c in free)
        seen = set(free)
        while queue:
            cell, first = queue.popleft()
            if cell == self.apple:
                return first
            for near in self.neighbors(cell):
                if near not in blocked and near not in seen:
                    seen.add(near)
                    queue.append((near, first))
        return self.rng.choice(free) if free else None

    def step(self):
        if self.over:
            return
        cell = self.next_cell()
        if cell is None:        # the snake trapped itself
            self.over = self.won = True
            return
        self.steps += 1
        self.snake.appendleft(cell)
        if self.steps % GROW_EVERY:
            self.snake.pop()
        if cell == self.apple:
            self.over = True
