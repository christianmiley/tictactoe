# Tic Tac Toe

Many computer programs work with grids of data — pixels on a screen, cells
in a spreadsheet, tiles on a game board. A common way to represent a grid in
code is a **2D array** (in Python, a list of lists). Knowing how to read
from, write to, and reason about a 2D array is a building block for game
engines, image processing, simulations, and a lot more.

This assignment asks you to implement the four core functions that make a
game of Tic Tac Toe work: validating moves, placing moves, detecting a
winner, and checking for a full board. Once those functions are correct, the
surrounding game logic (already provided) lets you actually play — against
another person or against a simple bot.

## Files

- `ttt_functions.py` — Where you write the four functions: `is_valid_move`,
  `place_move`, `check_winner`, and `is_board_full`. Function signatures and
  docstrings are already provided; do not change them.
- `ttt_unit_tests.py` — Correctness tests for each of the four functions,
  including edge cases (out-of-range moves, occupied spots, row/column/
  diagonal wins, empty and full boards).
- `game.py` — The interactive game runner (already provided). Once your
  functions work, you'll play the finished game by running this file.
- `bot.py` — A simple rule-based bot (already provided) that lets you play
  against the computer in single-player mode.

## Getting your own copy

You'll work on your own copy of this project on GitHub so you can commit your
changes as you go.

1. On the GitHub page for this repository, click the green **Use this template**
   button and choose **Create a new repository**. This creates a fresh copy of
   the project under *your* GitHub account.
2. On your new repository's page, click the green **Code** button and copy the
   URL.
3. In a terminal on your computer, clone your copy:

   ```
   git clone <the URL you copied>
   cd tictactoe
   ```

4. As you make progress, save your work back to GitHub:

   ```
   git add .
   git commit -m "describe what you changed"
   git push
   ```

## Getting updates from the teacher

If your teacher updates the starter project (for example, adds new test cases),
you can pull those changes into your own copy. You only need to set this up
once:

```
git remote add upstream https://github.com/christianmiley/tictactoe.git
```

After that, whenever there are updates to grab:

```
git fetch upstream
git merge upstream/main
```

Your own work in `ttt_functions.py` won't be touched — the merge just brings
in the teacher's changes to the test files.

## Setup

This project uses only the Python standard library. There's nothing to
install, but for consistency with other assignments you can still run:

```
pip install -r requirements.txt
```

## How to run the tests

Unlike the algorithm-comparison assignments, this project doesn't have a
sanity test or a performance suite — there are no competing approaches to
graph. Instead, the workflow is:

1. **Unit tests** — check correctness of each function across edge cases:

   ```
   python ttt_unit_tests.py
   ```

   You should see every case pass for all four functions before moving on.

2. **Play the game** — once your functions pass the unit tests, the game
   itself is the demonstration that everything works together:

   ```
   python game.py
   ```

   You'll be asked to choose between 2-player mode or playing against the
   bot. Try a few games — including ones that end in a win, a tie, and ones
   where you try to make invalid moves — to verify the integration end to
   end.
