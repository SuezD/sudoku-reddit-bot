# Sudoku Reddit Bot

This bot monitors posts in [r/sudoku](https://www.reddit.com/r/sudoku/) with the "Request Puzzle Help" flair. It analyzes the puzzle and comments with the next logical step.

## Features

- Detects new help requests in r/sudoku
- Parses Sudoku puzzles from posts
- Suggests the next move (or if the puzzle is invalid) as a comment

## Usage

1. Clone the repo
2. Ensure you have Python 3.10 or higher and pip installed
3. Install dependencies using `pyproject.toml`:
  ```bash
  pip install .
  ```
4. Configure Reddit API credentials in `.env` for local deveopment
5. Run the bot:
  ```bash
  python bot.py
  ```
