# Number Guessing Game + Binary Search Bot

A terminal guessing game, plus a bot that finds any number in at most floor(log2 n) + 1 guesses, compared against a bot that guesses 1, 2, 3, ... in order.

## How to run

```
python guess.py
```

Choose 1 to play, 2 to watch the bot solve a random number, or 3 to compare the two bots over a whole range.

To run the tests:

```
pip install pytest
pytest
```

## Results

Each bot was run against every possible secret number in the range.

| Range | Binary bot max | Binary bot average | Linear bot max | Linear bot average |
|-------|----------------|--------------------|----------------|--------------------|
| 1-100 | 7 | 5.80 | 100 | 50.50 |
| 1-1000 | 10 | 8.99 | 1000 | 500.50 |

The binary bot's worst case matches the theory: each guess halves the remaining numbers, so n numbers need at most floor(log2 n) + 1 guesses. The linear bot's worst case grows with n, so it does not scale.

## What I learned

(Write two or three sentences in your own words here.)
