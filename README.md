# Simple hangman-like game made for AI for Software Development course.
Note for professor: this readme isn't generated. You can refer to JOURNAL.md for proof

## How to play
- At the start of the match you will be prompted to enter `size` of the word to guess, amount of `attempts` (lives) and how much `time` do you have to guess.
- Then, after you win, lose all lives or run out of time, you will be asked if you wish to `continue`, to `stop` or to `configure`. Choosing `configure` means that you will be prompted to enter new `size`, `attempts` and `time`.
- After you choose to quit, some end-game `stats` will be shown.
- You can replace `words.txt` with any other file of the same structure.

## How to test
- Set up and activate virtual environment. From it run `pip install -r requirements.txt`
- Then run `test_main.py` with pytest (or run them via tests tab in your IDE)
- Tests which use `@pytest.mark.parametrize` can be easily extended - just add more elements to second parameter of the function

## Credits
words.txt taken from https://github.com/powerlanguage/word-lists/blob/master/1000-most-common-words.txt

![Alt Text](https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExa3Q3aTdzemp1NHFoN2h2cmY4dHlubWYwcmtlczlkaGV5NDF3cjd5biZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/13HBDT4QSTpveU/giphy.gif)