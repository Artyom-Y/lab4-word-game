from io import StringIO

import pytest

from main import configure_game, pick_word, update_game_state


@pytest.fixture
def game_stats() -> dict:
    return {
        "wins": 0,
        "losses": 0,
        "correct": 0,
        "incorrect": 0,
        "guesses": {"round0": []},
    }


def test_update_game_state_adds_correct_letter_without_losing_life(game_stats):
    guessed_letters, lives, updated_stats = update_game_state(
        "apple", [], 0, "a", 5, game_stats
    )

    assert guessed_letters == ["a"], "Correct guesses should be added to guessed_letters."
    assert lives == 5, "A correct guess should not cost a life."
    assert updated_stats["correct"] == 1, "Correct guess counter should increase by one."
    assert updated_stats["incorrect"] == 0, "Incorrect guess counter should stay unchanged."


def test_update_game_state_removes_life_for_wrong_guess(game_stats):
    guessed_letters, lives, updated_stats = update_game_state(
        "apple", [], 0, "f", 5, game_stats
    )

    assert guessed_letters == [], "Wrong guesses should not reveal any letters."
    assert lives == 4, "A wrong guess should remove exactly one life."
    assert updated_stats["correct"] == 0, "Correct guess counter should stay unchanged."
    assert updated_stats["incorrect"] == 1, "Incorrect guess counter should increase by one."


@pytest.mark.parametrize("guess", ["10.0", "ab", "?", "ä"])
def test_update_game_state_rejects_invalid_guess_format(game_stats, guess):
    with pytest.raises(ValueError, match="Incorrect input format"):
        update_game_state("apple", [], 0, guess, 5, game_stats)


def test_update_game_state_rejects_duplicate_guess(game_stats):
    game_stats["guesses"]["round0"] = ["a"]

    with pytest.raises(ValueError, match="Letter already checked"):
        update_game_state("apple", [], 0, "a", 5, game_stats)


def test_pick_word_uses_only_valid_candidates(monkeypatch):
    fake_words_file = StringIO("apple\nberry\npeach1\npear\nAPPLE\n")
    monkeypatch.setattr("builtins.open", lambda *args, **kwargs: fake_words_file)

    result = pick_word("apple", 5)

    assert result == "berry", "pick_word should ignore invalid entries and the previous word."


def test_pick_word_raises_when_no_valid_candidates_exist(monkeypatch):
    fake_words_file = StringIO("apple\npear\n12345\n")
    monkeypatch.setattr("builtins.open", lambda *args, **kwargs: fake_words_file)

    with pytest.raises(ValueError, match="No valid words found!"):
        pick_word("apple", 5)


@pytest.mark.parametrize(
    ("user_input", "expected"),
    [
        ("5 4 60", (5, 4, 60)),
        ("", (6, 5, 120)),
        ("0 5 120", (6, 5, 120)),
    ],
)
def test_configure_game_returns_expected_values(monkeypatch, user_input, expected):
    monkeypatch.setattr("builtins.input", lambda _: user_input)

    result = configure_game()

    assert result == expected, "configure_game should either parse valid input or fall back to defaults."