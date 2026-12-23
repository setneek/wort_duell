"""Wort-Duell - console version

A small vocabulary quiz. You get a word and 3 German options.
Correct answer = points, wrong answer = lose a life.
"""

from __future__ import annotations

import random

from words import Word, WORDS

START_LIVES = 3
POINTS_PER_CORRECT = 5
WIN_SCORE = 100


class WortDuell:

    def __init__(self, words: list[Word] | None = None) -> None:
        self.words = words if words is not None else WORDS
        self.score = 0
        self.lives = START_LIVES

        unique_germans = {word.german for word in self.words}
        if len(unique_germans) < 3:
            raise ValueError("At least 3 different German words are required.")

    def _create_question(self, correct: Word) -> tuple[str, str, list[str]]:
        # Creates 1 correct and 2 incorrect options
        wrong_pool = [w.german for w in self.words if w.german != correct.german]
        wrongs = random.sample(wrong_pool, k=min(2, len(wrong_pool)))

        options = [correct.german] + wrongs
        random.shuffle(options)

        return correct.english, correct.german, options

    def _get_answer(self, num_options: int) -> int:
        """Read and validate user input."""
        valid = {str(i) for i in range(1, num_options + 1)}

        while True:
            answer = input(f"Your answer (1-{num_options}): ").strip()
            if answer in valid:
                return int(answer)
            print(f"Please enter a number from 1 to {num_options}.")

    def _ask_question(self, word: Word) -> bool:
        english, german, options = self._create_question(word)

        print(f'\nWhat is "{english}" in German?')
        for idx, option in enumerate(options, start=1):
            print(f"{idx}) {option}")

        choice = self._get_answer(len(options))

        if options[choice - 1] == german:
            print(f"Richtig! +{POINTS_PER_CORRECT} Punkte")
            return True

        print(f"Falsch! Richtige Antwort: {german}")
        return False

    def _show_status(self) -> None:
        print(f"\nScore: {self.score}/{WIN_SCORE} | Lives: {self.lives}")

    def play(self) -> tuple[str, int]:
        self.score = 0
        self.lives = START_LIVES

        questions = random.sample(self.words, len(self.words))

        for word in questions:
            self._show_status()

            if self._ask_question(word):
                self.score += POINTS_PER_CORRECT
            else:
                self.lives -= 1

            if self.score >= WIN_SCORE:
                return "win", self.score
            if self.lives == 0:
                return "lose", self.score

        return "finished", self.score


def show_result(result: str, score: int) -> None:
    print("\n==============================")
    if result == "win":
        print(f"You win! Final score: {score}")
    elif result == "lose":
        print(f"Game over - no lives left. Final score: {score}")
    else:
        print(f"No more words. Final score: {score}")
    print("==============================")


def ask_play_again() -> bool:
    while True:
        answer = input("\nPlay again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")