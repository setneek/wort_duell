"""Wort-Duell - Main file

This is the starting point of the game.
Choose 1 for console version or 2 for the graphical version.
"""

def main() -> None:
    print(" ⁕⁕Wort-Duell⁕⁕ ")
    print("1) Console version")
    print("2) GUI version")
    
    choice = input("Choose (1 or 2): ").strip()
    while choice not in ("1", "2"):
        print("Invalid choice. Please enter 1 or 2.")
        choice = input("Choose (1 or 2): ").strip()

    if choice == "1":
        from game import WortDuell, show_result, ask_play_again, WIN_SCORE, START_LIVES

        print("\n⁕⁕⁕ Console Mode ⁕⁕⁕")
        print(f"Reach {WIN_SCORE} points to win. You have {START_LIVES} lives.")

        try:
            game = WortDuell()
            while True:
                result, score = game.play()
                show_result(result, score)
                if not ask_play_again():
                    break
        except (KeyboardInterrupt, EOFError):
            print()
        print("Have a nice day!\nDeveloped by Seyedehsetayesh Nikaeen")

    elif choice == "2":
        from gui import main as gui_main
        gui_main()


if __name__ == "__main__":
    main()