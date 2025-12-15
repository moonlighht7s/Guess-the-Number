import tkinter as tk
import random

# --- Game Configuration Variables (Dynamic) ---
MIN_NUM = 1
MAX_NUM = 0
MAX_ATTEMPTS = 0
SECRET_NUMBER = 0
attempts_left = 0
last_distance = None


def start_new_game(min_val, max_val, attempts):
    """Initializes a new game with selected difficulty settings."""
    global MIN_NUM, MAX_NUM, MAX_ATTEMPTS, SECRET_NUMBER, attempts_left, last_distance

    MIN_NUM = min_val
    MAX_NUM = max_val
    MAX_ATTEMPTS = attempts
    SECRET_NUMBER = random.randint(MIN_NUM, MAX_NUM)
    attempts_left = MAX_ATTEMPTS
    last_distance = None

    # Reset GUI elements
    window.config(bg="#e0e0e0")
    instruction_label.config(text=f"Guess a number between {MIN_NUM} and {MAX_NUM}!")
    result_label.config(text="Enter your guess above.", fg="black")
    entry_guess.config(state=tk.NORMAL)
    guess_button.config(state=tk.NORMAL)
    entry_guess.delete(0, tk.END)

    # Hide difficulty buttons after selection
    easy_button.pack_forget()
    medium_button.pack_forget()
    hard_button.pack_forget()
    restart_button.pack(pady=5)  # Show restart button


def check_guess():
    """Handles the logic when the 'Guess' button is clicked."""
    global attempts_left, last_distance

    try:
        guess = int(entry_guess.get())

        if not (MIN_NUM <= guess <= MAX_NUM):
            result_label.config(text=f"Error: Enter a number between {MIN_NUM} and {MAX_NUM}.", fg="orange")
            return

        attempts_left -= 1
        current_distance = abs(guess - SECRET_NUMBER)

        # --- Game Logic & Feedback ---
        if guess == SECRET_NUMBER:
            feedback = f"Congratulations! You guessed the number {SECRET_NUMBER}!"
            color = "#4CAF50"  # Green
            end_game()
        elif attempts_left <= 0:
            feedback = f"Game Over. The secret number was {SECRET_NUMBER}."
            color = "#f44336"  # Red
            end_game()
        else:
            if last_distance is None or current_distance < last_distance:
                hint = "Getting HOTTER! 🔥"
            else:
                hint = "Getting COLDER! 🧊"

            feedback = f"{hint} Attempts left: {attempts_left}"
            color = "#2196F3"  # Blue for hints

        last_distance = current_distance
        result_label.config(text=feedback)
        window.config(bg=color)

    except ValueError:
        result_label.config(text="Invalid input! Please enter a whole number.", fg="orange")

    entry_guess.delete(0, tk.END)


def end_game():
    """Disables controls after game end."""
    entry_guess.config(state=tk.DISABLED)
    guess_button.config(state=tk.DISABLED)


def show_difficulty_selection():
    """Resets UI to select difficulty level for a new game."""
    restart_button.pack_forget()
    window.config(bg="#e0e0e0")
    instruction_label.config(text="Select Difficulty Level:")
    result_label.config(text="")

    easy_button.pack(pady=5)
    medium_button.pack(pady=5)
    hard_button.pack(pady=5)


# --- GUI Setup (Tkinter) ---

window = tk.Tk()
window.title("Guess the Number Game")
window.geometry("400x300")
window.configure(bg="#e0e0e0")

instruction_label = tk.Label(window, text="Welcome to Guess the Number!",
                             bg="#e0e0e0", font=("Helvetica", 14, "bold"))
instruction_label.pack(pady=10)

# Entry Field for User Input (created early but disabled until game starts)
entry_guess = tk.Entry(window, width=15, font=("Helvetica", 14), justify='center', state=tk.DISABLED)
entry_guess.pack(pady=5)

# Guess Button (disabled until game starts)
guess_button = tk.Button(window, text="GUESS", command=check_guess,
                         font=("Helvetica", 10, "bold"), bg="#4CAF50", fg="white",
                         state=tk.DISABLED)
guess_button.pack(pady=10)

# Result Label
result_label = tk.Label(window, text="Select Difficulty Below.",
                        bg="#e0e0e0", font=("Helvetica", 11), wraplength=350)
result_label.pack(pady=15)

# --- Difficulty Buttons (New Feature) ---
# Commands pass the parameters using a lambda function
easy_button = tk.Button(window, text="Easy (1-10, 10 tries)", command=lambda: start_new_game(1, 10, 10))
medium_button = tk.Button(window, text="Medium (1-50, 10 tries)", command=lambda: start_new_game(1, 50, 10))
hard_button = tk.Button(window, text="Hard (1-100, 7 tries)", command=lambda: start_new_game(1, 100, 7))

# --- Restart Button (New Feature) ---
# The command for restart button simply calls the function to show difficulty selection again
restart_button = tk.Button(window, text="Restart Game", command=show_difficulty_selection)

# Initial view: Show difficulty selection
show_difficulty_selection()

# Start the GUI event loop
window.mainloop()