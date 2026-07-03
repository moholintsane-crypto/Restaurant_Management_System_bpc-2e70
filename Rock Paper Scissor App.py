import tkinter as tk
from tkinter import messagebox
import random

# Initialize variables to keep track of scores
player_score = 0
computer_score = 0

# Game logic to determine the winner
def play_game(player_choice):
    global player_score, computer_score
    
    choices = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(choices)
    
    # Determine the result
    if player_choice == computer_choice:
        result_text = f"Both chose {player_choice}. It's a Tie!"
    elif (player_choice == 'Rock' and computer_choice == 'Scissors') or \
         (player_choice == 'Paper' and computer_choice == 'Rock') or \
         (player_choice == 'Scissors' and computer_choice == 'Paper'):
        player_score += 1
        result_text = f"You Win! {player_choice} beats {computer_choice}."
    else:
        computer_score += 1
        result_text = f"You Lose! {computer_choice} beats {player_choice}."
    
    # Update UI labels
    lbl_choice.config(text=f"Your Choice: {player_choice} | Computer's Choice: {computer_choice}")
    lbl_result.config(text=result_text)
    lbl_score.config(text=f"Player Score: {player_score} | Computer Score: {computer_score}")

# Reset the game scores and text
def reset_game():
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    lbl_choice.config(text="Your Choice: None | Computer's Choice: None")
    lbl_result.config(text="Choose Rock, Paper, or Scissors to start!")
    lbl_score.config(text="Player Score: 0 | Computer Score: 0")

# Setup the main Tkinter Window
root = tk.Tk()
root.title("Rock Paper Scissors - GUI App")
root.geometry("500x400")
root.configure(bg="#f0f0f0")

# Heading Label
lbl_heading = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 20, "bold"), bg="#f0f0f0")
lbl_heading.pack(pady=15)

# Instruction Label
lbl_instruction = tk.Label(root, text="Make your move below:", font=("Arial", 12), bg="#f0f0f0")
lbl_instruction.pack(pady=5)

# Frame for Buttons
btn_frame = tk.Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=10)

# Buttons for User Choices
btn_rock = tk.Button(btn_frame, text="Rock", font=("Arial", 12), width=10, bg="#ffcccb", command=lambda: play_game('Rock'))
btn_rock.pack(side=tk.LEFT, padx=10)

btn_paper = tk.Button(btn_frame, text="Paper", font=("Arial", 12), width=10, bg="#add8e6", command=lambda: play_game('Paper'))
btn_paper.pack(side=tk.LEFT, padx=10)

btn_scissors = tk.Button(btn_frame, text="Scissors", font=("Arial", 12), width=10, bg="#90ee90", command=lambda: play_game('Scissors'))
btn_scissors.pack(side=tk.LEFT, padx=10)

# Labels to display results and choices
lbl_choice = tk.Label(root, text="Your Choice: None | Computer's Choice: None", font=("Arial", 11), bg="#f0f0f0")
lbl_choice.pack(pady=15)

lbl_result = tk.Label(root, text="Choose Rock, Paper, or Scissors to start!", font=("Arial", 12, "italic"), bg="#f0f0f0")
lbl_result.pack(pady=10)

# Scoreboard Label
lbl_score = tk.Label(root, text="Player Score: 0 | Computer Score: 0", font=("Arial", 14, "bold"), bg="#f0f0f0")
lbl_score.pack(pady=15)

# Reset Button
btn_reset = tk.Button(root, text="Reset Game", font=("Arial", 10, "bold"), bg="black", fg="white", command=reset_game)
btn_reset.pack(pady=10)

# Start the application
root.mainloop()
