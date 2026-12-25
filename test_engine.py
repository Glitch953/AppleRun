import unittest
from collections import deque

from engine import WIDTH, Game


class TestGame(unittest.TestCase):
    def test_snake_gets_closer(self):
        game = Game(seed=1)
        game.apple = (8, 2)
        game.step()
        self.assertEqual(game.snake[0], (3, 2))

    def test_snake_eats_apple(self):
        game = Game()
        game.apple = (3, 2)
        game.step()
        self.assertTrue(game.over)
        self.assertFalse(game.won)

    def test_apple_stays_on_board(self):
        game = Game()
        game.apple = (WIDTH - 1, 0)
        game.move_apple(1, 0)
        self.assertEqual(game.apple, (WIDTH - 1, 0))

    def test_apple_cannot_enter_snake(self):
        game = Game()
        game.apple = (3, 2)
        game.move_apple(-1, 0)
        self.assertEqual(game.apple, (3, 2))

    def test_grows_and_speeds_up(self):
        game = Game()
        for _ in range(6):
            game.step()
        self.assertEqual(len(game.snake), 4)
        game.steps = 1000
        self.assertEqual(game.delay(), 90)

    def test_trapped_snake_loses(self):
        game = Game()
        game.snake = deque([(0, 0), (1, 0), (1, 1), (0, 1), (0, 2)])
        game.step()
        self.assertTrue(game.won)


if __name__ == "__main__":
    unittest.main()
