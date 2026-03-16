from random import choice
from time import monotonic
import string

english_letters = string.ascii_lowercase


def pick_word(prev: str, size: int = 6):
    """Return a random lowercase word from words.txt matching the requested size.

    The selected word must contain only alphabetic characters and must differ
    from the previous round's word.
    """
    with open("words.txt", "r") as f:
        lines = [line.strip().lower() for line in f]
    words = [
        w
        for w in lines
        if len(w) == size and all([ch in english_letters for ch in w]) and w != prev
    ]

    if not words:
        raise ValueError("No valid words found!")

    return choice(words)


def update_game_state(
    secret_word: str,
    guessed_letters: list[str],
    round_num: int,
    guess: str,
    lives: int,
    game_stats: dict,
    vs_mode: bool
) -> tuple[list[str], int, dict]:
    """Apply one guess and return updated guessed letters and remaining lives.

    Raises:
        ValueError: If the guess format is invalid or already attempted this round.
    """
    current_guesses = game_stats["guesses"][f"round{round_num}"]
    move = len(current_guesses)

    letter = guess.strip().lower()
    if len(letter) != 1 or not letter in english_letters:
        raise ValueError("Incorrect input format")
    if letter in current_guesses:
        raise ValueError("Letter already checked")
    
    # checking CPU's move only updates guessed_letters
    if vs_mode and move % 2 != 0:
        if letter in secret_word:
            return (guessed_letters + [letter], lives, game_stats)
        return (guessed_letters, lives, game_stats)
    else:
        if letter in secret_word:
            game_stats["correct"] += 1
            return (guessed_letters + [letter], lives, game_stats)
        game_stats["incorrect"] += 1
        return (guessed_letters, lives - 1, game_stats)


def configure_game() -> tuple[int, int, int, bool]:
    """Get user input for size/lives/time_limit in format: '<size> <lives> <time_limit> <VS_mode>'."""
    configs = input("Please enter size/lives/time/VS_mode with space between: ")
    try:
        size, lives, time_limit, vs_mode = [int(el) for el in configs.split()]
    except ValueError:
        print("Invalid format, setting to default")
        size, lives, time_limit, vs_mode = 6, 5, 120, 0
    if size <= 0 or lives <= 0 or time_limit <= 0:
        print("Invalid values, setting to default")
        size, lives, time_limit, vs_mode = 6, 5, 120, 0
    return (size, lives, time_limit, vs_mode)


def next_or_stop(option=None) -> str:
    """Prompt for next action: continue, stop, or reconfigure."""
    while option not in ["y", "n", "c"]:
        option = input("Do you wish to continue (y/n/c)? ").strip().lower()
    return option

def CPU_guess(game_stats, round_num) -> tuple[str, str]:
    current_guesses = game_stats["guesses"][f"round{round_num}"]
    available_letters = [letter for letter in english_letters if letter not in current_guesses]
    bot_guess = choice(available_letters)
    return bot_guess, f"CPU guesses {bot_guess}"


def main() -> None:
    """The main game loop."""
    is_playing = True
    prev_word = None
    round_num = 0
    stats = {"wins": 0, "losses": 0, "correct": 0, "incorrect": 0, "guesses": {}}
    size, default_lives, time_limit, vs_mode = configure_game()

    while is_playing:
        lives = default_lives  # Reset lives so as not to be stuck in a loop
        round_num += 1
        answer = pick_word(prev_word, size)
        prev_word = answer
        guessed_letters = []
        stats["guesses"][f"round{round_num}"] = []
        deadline = monotonic() + time_limit
        round_active = True

        while round_active and lives > 0:
            # input() is blocking, so timeout is only enforced after Enter is pressed.
            remaining = int(deadline - monotonic())
            if remaining <= 0:
                stats["losses"] += 1
                print(f"You took too long! The word was '{answer}'")
                round_active = False
                break

            current_move = len(stats["guesses"][f"round{round_num}"])

            print(
                "".join(
                    [
                        char.upper() if char in guessed_letters else "_"
                        for char in answer
                    ]
                )
            )

            if current_move % 2 != 0 and vs_mode: # bot moves on uneven turns
                guess, message = CPU_guess(stats, round_num)
                print(message)
            else:
                guess = input(f"Enter your guess ({lives} lives, {remaining}s left): ")

            try:
                guessed_letters, lives, stats = update_game_state(
                    answer,
                    guessed_letters,
                    round_num,
                    guess,
                    lives,
                    stats,
                    vs_mode
                )
            except ValueError as err:
                print(err)
                continue

            # Artem: I tried my best separating logic/UI, but sometimes it makes things much more difficult.
            # Plus, this code is responsible for outputting/restarting, which is part of UI.
            stats["guesses"][f"round{round_num}"].append(guess.lower())
            won = all(ch in guessed_letters for ch in set(answer))

            if won:
                stats["wins"] += 1
                round_active = False
                print(f"You win, congrats :) The word is '{answer}'")

            elif lives == 0:
                stats["losses"] += 1
                print(f"Out of lives. The word was '{answer}'")
                round_active = False

        next_game = next_or_stop()
        if next_game == "c":
            size, default_lives, time_limit, vs_mode = configure_game()
        if next_game == "y":
            print(f"Time for round {round_num + 1}!")
        if next_game == "n":
            is_playing = False

    games = [stats["guesses"][round_name] for round_name in stats["guesses"]]
    fastest_round = min(len(game) for game in games)

    print("--The results are in!")
    print(f"--Total wins: {stats['wins']}, Total losses: {stats['losses']}")
    print(f"--Fastest game was {fastest_round} guesses")
    print(f"--Total correct guesses: {stats['correct']}")
    print(f"--Total incorrect guesses: {stats['incorrect']}")


if __name__ == "__main__":
    main()
