# My Original Thinking

## States:
1. START_ROUND - Load/choose a valid word, reset lives, clear guessed letters.
2. VALIDATE_GUESS - Check input rules: one letter, alphabetic, not already guessed. Change the guessed_letters and lives accordingly.
3. CHECK_END - If word fully revealed or If lives reach zero -> PLAY_OR_EXIT.
4. PLAY_OR_EXIT - Start a new round or stop. If user wants to stop, show the results (e.g.: win/loss count, how many guesses did user take per round).

## Variables: 
1. is_playing(boolean) - True by default. When user doesn't want to continue the round, it's set to False. If it's False - we break the game loop.
2. lives(int) - Reset when a new round starts. The user is given an option to choose the amount of guesses they can make. 5 by default. Reduced after each incorrect guess.
3. guesses(dict) - Dictionary for storing user's guesses. The structure is like {"game1": ["a", "b"], "game2": ["a", "b", "c"]}. The guesses are in chronological order (At first it was a nested dictionary, but I changed my mind after AI's suggestion)
4. guessed_letters(list) - Reset when a new round starts. Stores letters the user already tried and passed into update_game_state function. Contains no duplicates, all letters are lowercase.
5. secret_word(str) - Picked using pick_word at the start of each round. Default size is 6.

## Rules and invariants
1. The game consist of rounds (1 round = 1 word).
2. The user has set amount of lives to guess the word. When they run out of lives, the round is lost.
3. We don't deduct a life for guessing the same character again.
4. At the end of the round the user is prompted to either continue playing (start new round) or stop playing (display stats).
5. We don't pick the same word twice.
6. No while True loops (but we may use while/for loops)
7. User wins when guessed_letters has all letters from secret_word.
8. When the user guesses correctly, all the corresponding letters in secret_word are revealed.
9. prev_word finds a word with no special characters / spaces / numbers. Only 26 english letters.
10. guesses dictionary isn't reset, we just add a new "game" key at the start of the new round.

## Bugs and edge cases
1. Continuing when lives = 0 (the round is lost when lives reaches zero).
2. Case sensitivity - "A" and "a" should be treated as the same guess.
3. Incorrect input - If the input doesn't fit into one character format, we need to ask the user to re-enter the guess, instead of reducing the amount of lives.
4. The prev_word shouldn't check if the word is "logical", i.e. that it's an actual word.
5. Not resetting guessed_letters and lives at the start of new round.

## Auto play - new feature
1. In configure game we may choose to turn on "versus mode". We're gonna be competing against the computer (CPU) to guess.
2. CPU picks a random letter (but never the same one).
3. CPU and player take turns guessing the word.
4. The idea is to guess more letters than CPU does. When CPU guesses the letter, we don't get points. So at the end of the round, we can calculate (length of the answer - our correct guesses). That number would be the amount of letter CPU guessed. We display the corresponding message, but it doesn't affect the after-game stats.