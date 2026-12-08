# main.py
# Run this file to start the game:  python main.py

import tkinter as tk
from game import Game


def main():
    root = tk.Tk()
    root.title("Galaxy Defender")
    root.resizable(False, False)
    Game(root)
    root.mainloop()


if __name__ == "__main__":
    main()
