"""GUI version of Wort-Duell using tkinter.

Same game as the console version, but with a graphical interface.
Shows 3 answer options and displays lives as hearts.
"""

import random
import tkinter as tk

from words import Word, WORDS
from game import START_LIVES, POINTS_PER_CORRECT, WIN_SCORE


BG_COLOR = "#fce7f3"          
CARD_COLOR = "#fbcfe8"        
TEXT_COLOR = "#831843"      
TITLE_COLOR = "#7c3aed"       
NEXT_BTN_COLOR = "#a78bfa" 
CORRECT_COLOR = "#16a34a"     
WRONG_COLOR = "#dc2626"     
BUTTON_COLOR = "#93c5fd"      
BUTTON_HOVER = "#60a5fa"
BUTTON_TEXT = "#1e3a8a"
HEART_COLOR = "#ef4444"


class WortDuellGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Wort-Duell")
        self.root.geometry("540x560")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)

        self.words = WORDS
        self.score = 0
        self.lives = START_LIVES
        self.current_word = None
        self.options = []
        self.remaining_words = []

        self.pending_result = None

        self._build_ui()
        self.start_new_game()

    def _build_ui(self) -> None:
        header = tk.Frame(self.root, bg=BG_COLOR, pady=12)
        header.pack()

        tk.Label(
            header,
            text="Wort-Duell",
            font=("Segoe UI", 24, "bold"),
            fg=TITLE_COLOR,
            bg=BG_COLOR
        ).pack()

        status_frame = tk.Frame(header, bg=BG_COLOR)
        status_frame.pack(pady=6)

        self.lbl_score = tk.Label(
            status_frame, text="", font=("Segoe UI", 12),
            fg=TEXT_COLOR, bg=BG_COLOR
        )
        self.lbl_score.pack(side="left")

        self.lbl_hearts = tk.Label(
            status_frame, text="", font=("Segoe UI", 14),
            fg=HEART_COLOR, bg=BG_COLOR
        )
        self.lbl_hearts.pack(side="left", padx=(12, 0))

        # Main content area
        self.content_frame = tk.Frame(self.root, bg=BG_COLOR)
        self.content_frame.pack(fill="both", expand=True)

        # Widgets
        self.game_frame = tk.Frame(self.content_frame, bg=BG_COLOR)
        self.game_frame.pack(fill="both", expand=True)

        # Question Card
        self.question_frame = tk.Frame(self.game_frame, bg=CARD_COLOR, padx=20, pady=18)
        self.question_frame.pack(padx=30, pady=10, fill="x")

        self.lbl_question = tk.Label(
            self.question_frame, text="", font=("Segoe UI", 14),
            fg=TEXT_COLOR, bg=CARD_COLOR, wraplength=450, justify="center"
        )
        self.lbl_question.pack()

        # Options
        self.options_frame = tk.Frame(self.game_frame, bg=BG_COLOR, pady=12)
        self.options_frame.pack()

        self.option_buttons = []
        for i in range(3):
            btn = tk.Button(
                self.options_frame, text="", width=34, height=2,
                font=("Segoe UI", 11), bg=BUTTON_COLOR, fg=BUTTON_TEXT,
                disabledforeground=BUTTON_TEXT,
                activebackground=BUTTON_HOVER, activeforeground=BUTTON_TEXT,
                relief="flat", bd=0, cursor="hand2",
                command=lambda idx=i: self.check_answer(idx)
            )
            btn.pack(pady=5)
            self.option_buttons.append(btn)

        # Feedback
        self.lbl_feedback = tk.Label(
            self.game_frame, text="", font=("Segoe UI", 12, "bold"), bg=BG_COLOR
        )
        self.lbl_feedback.pack(pady=8)

        # Control Buttons
        self.control_frame = tk.Frame(self.game_frame, bg=BG_COLOR, pady=6)
        self.control_frame.pack()

        self.btn_next = tk.Button(
            self.control_frame, text="Next Question", width=16,
            font=("Segoe UI", 10, "bold"), bg=NEXT_BTN_COLOR, fg="white",
            activebackground="#8b5cf6", relief="flat", cursor="hand2",
            state="disabled", command=self.next_question
        )
        self.btn_next.pack(side="left", padx=8)

        self.btn_restart = tk.Button(
            self.control_frame, text="New Game", width=16,
            font=("Segoe UI", 10), bg="#64748b", fg="white",
            activebackground="#475569", relief="flat", cursor="hand2",
            command=self.start_new_game
        )
        self.btn_restart.pack(side="left", padx=8)

        # Result (hidden at start)
        self.result_frame = tk.Frame(self.content_frame, bg=BG_COLOR)

        self.lbl_result_title = tk.Label(
            self.result_frame, text="", font=("Segoe UI", 22, "bold"),
            bg=BG_COLOR
        )
        self.lbl_result_title.pack(pady=(40, 10))

        self.lbl_result_score = tk.Label(
            self.result_frame, text="", font=("Segoe UI", 14),
            fg=TEXT_COLOR, bg=BG_COLOR
        )
        self.lbl_result_score.pack(pady=8)

        self.btn_play_again = tk.Button(
            self.result_frame, text="Play Again", width=18, height=2,
            font=("Segoe UI", 11, "bold"), bg=TITLE_COLOR, fg="white",
            activebackground="#6d28d9", relief="flat", cursor="hand2",
            command=self.start_new_game
        )
        self.btn_play_again.pack(pady=25)

    def _show_game(self) -> None:
        self.result_frame.pack_forget()
        self.game_frame.pack(fill="both", expand=True)

    def _show_result(self, result: str) -> None:
        self.game_frame.pack_forget()

        if result == "win":
            self.lbl_result_title.config(text="🎉 You Win!", fg=CORRECT_COLOR)
        elif result == "lose":
            self.lbl_result_title.config(text="💔 Game Over", fg=WRONG_COLOR)
        else:
            self.lbl_result_title.config(text="📝 Finished", fg=TITLE_COLOR)

        self.lbl_result_score.config(text=f"Final Score: {self.score}/{WIN_SCORE}")
        self.result_frame.pack(fill="both", expand=True)

    def _get_hearts(self) -> str:
        return "♥ " * self.lives + "♡ " * (START_LIVES - self.lives)

    def start_new_game(self) -> None:
        if self.pending_result:
            self.root.after_cancel(self.pending_result)
            self.pending_result = None

        self.score = 0
        self.lives = START_LIVES
        self.remaining_words = self.words.copy()
        random.shuffle(self.remaining_words)

        self.lbl_feedback.config(text="")
        self.btn_next.config(state="disabled")
        self._update_status()
        self._show_game()
        self.next_question()

    def next_question(self) -> None:
        if self.score >= WIN_SCORE:
            self._show_result("win")
            return
        if self.lives <= 0:
            self._show_result("lose")
            return
        if not self.remaining_words:
            self._show_result("finished")
            return

        self.current_word = self.remaining_words.pop()
        self._create_options()

        self.lbl_question.config(
            text=f'What is "{self.current_word.english}" in German?'
        )

        for i, btn in enumerate(self.option_buttons):
            btn.config(
                text=f"{i+1}) {self.options[i]}",
                state="normal",
                bg=BUTTON_COLOR,
                fg=BUTTON_TEXT,
                disabledforeground=BUTTON_TEXT
            )

        self.lbl_feedback.config(text="")
        self.btn_next.config(state="disabled")
        self._update_status()

    def _create_options(self) -> None:
        correct = self.current_word.german
        wrong_pool = [w.german for w in self.words if w.german != correct]
        wrongs = random.sample(wrong_pool, k=min(2, len(wrong_pool)))

        self.options = [correct] + wrongs
        random.shuffle(self.options)

    def check_answer(self, index: int) -> None:
        if self.current_word is None:
            return

        selected = self.options[index]
        correct = self.current_word.german

        for btn in self.option_buttons:
            btn.config(state="disabled")

        if selected == correct:
            self.score += POINTS_PER_CORRECT
            self.lbl_feedback.config(
                text=f"✓ Richtig! +{POINTS_PER_CORRECT} Punkte",
                fg=CORRECT_COLOR
            )
            self.option_buttons[index].config(
                bg="#22c55e", disabledforeground="white"
            )
        else:
            self.lives -= 1
            self.lbl_feedback.config(
                text=f"✗ Falsch! Richtig: {correct}",
                fg=WRONG_COLOR
            )
            self.option_buttons[index].config(
                bg="#ef4444", disabledforeground="white"
            )

            correct_index = self.options.index(correct)
            self.option_buttons[correct_index].config(
                bg="#22c55e", disabledforeground="white"
            )

        self._update_status()

        if self.score >= WIN_SCORE or self.lives <= 0:
            result = "win" if self.score >= WIN_SCORE else "lose"
            self.pending_result = self.root.after(
                800, lambda: self._show_result(result)
            )
        else:
            self.btn_next.config(state="normal")

    def _update_status(self) -> None:
        self.lbl_score.config(text=f"Score: {self.score}/{WIN_SCORE}")
        self.lbl_hearts.config(text=self._get_hearts())


def main() -> None:
    root = tk.Tk()
    WortDuellGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()