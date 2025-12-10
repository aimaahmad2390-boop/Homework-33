import tkinter as tk
import random

# Function to play the game
def play(user_choice):
    options = ["Rock", "Paper", "Scissor"]
    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissor") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissor" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(text=f"Your Choice: {user_choice}\nComputer's Choice: {computer_choice}\n\n{result}")


# Tkinter window
window = tk.Tk()
window.title("Rock Paper Scissor Game")
window.geometry("350x300")

title_label = tk.Label(window, text="Rock Paper Scissor", font=("Arial", 16))
title_label.pack(pady=10)

# Buttons
rock_button = tk.Button(window, text="Rock", width=15, command=lambda: play("Rock"))
rock_button.pack(pady=5)

paper_button = tk.Button(window, text="Paper", width=15, command=lambda: play("Paper"))
paper_button.pack(pady=5)

scissor_button = tk.Button(window, text="Scissor", width=15, command=lambda: play("Scissor"))
scissor_button.pack(pady=5)

# Result label
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=20)

window.mainloop()
