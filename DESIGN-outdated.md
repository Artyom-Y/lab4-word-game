I hope my markdown skills don't offend anybody

# Exercise 1
AI output:
>For a Hangman-style word game, a clean state model usually includes:

>NotStarted – game created, no guesses yet
>InProgress – active turn loop
>GuessAccepted – valid new guess processed
>InvalidGuess – bad input (empty, non-letter, wrong length)
>AlreadyGuessed – repeated guess
>Won – all letters/word found
>Lost – max mistakes reached
>Aborted/Quit (optional) – player exits early
>A practical design is to keep:

>Game lifecycle state (NotStarted, InProgress, Won, Lost, Quit)
>Last action result state (GuessAccepted, InvalidGuess, AlreadyGuessed)
>That separation improves readability and testing.

>Do you want a minimal enum-based FSM (for coursework simplicity) or a richer state machine with explicit transitions?

To me, this seems like an overkill. Some of these can be combined into one. I think
InProgress, InvalidGuess, AlreadyGuessed, Won, Lost are enough.

# Exercise 2

AI output:
>Common bugs in Word Guess / Hangman implementations:

>Off-by-one lives/errors
>Losing one turn too early or too late (>= maxMistakes vs > maxMistakes).

>Wrong win condition
>Marking win when unique letters are guessed, but not handling repeated letters correctly in display logic.

>Duplicate guess handling
>Repeated guesses incorrectly consume a life, or are not reported as already guessed.

>Case sensitivity issues
>A and a treated as different guesses.

>Input validation gaps
>Accepting empty input, whitespace, digits/symbols, multi-character input (when only one letter is allowed).

>State transition bugs
>Allowing guesses after game is already Won/Lost.
>Not resetting all state on restart (old guesses/lives leaking into new game).

>Mask/reveal logic errors
>Revealing only first occurrence of a letter instead of all occurrences.

>Word normalization problems
>Failing on words with hyphens/apostrophes/accents; mismatch between stored word and displayed mask.

>Scoring/stat tracking bugs
>Wins/losses or streak counters updated in the wrong branch.

>Random word selection pitfalls
>Non-random behavior due to poor seeding or selecting out-of-range index.

>UI-sync issues (if interactive app)
>Display not updated after guess; stale state shown to user.

>If you want, I can help you turn this into a bug checklist mapped to game states (NotStarted, InProgress, Won, Lost) for testing.

I thought of formatting the input before (like getting rid of whitespaces, special characters, etc) and handling restarting correctly.
But I wasn't 100% familiar with hangman, so some tips helped me better understand it. Also "Duplicate guess handling" helped.

# Exercise 3

My original function looks like this:
def update_game_state(secret_word, guessed_letters, guess):
    if guess in guessed_letters:
        return "Already guessed"
    else:
        guessed_letters.append(guess)
    return "".join([el if el == guess else "-" for el in secret_word])

The presentation says "no loops". I looked into it and concluded no-loop implementation would involve either complex python methods or RegEx. I though that would be overcomlicating things. Please let me know if there was a simple solution

