import tkinter as tk
from tkinter import messagebox
import random

# Create window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("500x400")
root.config(bg="black")

# Load images (make sure rock.png, paper.png, scissors.png are in the same folder)
rock_img = tk.PhotoImage(file="rock.png")
paper_img = tk.PhotoImage(file="paper.png")
scissors_img = tk.PhotoImage(file="scissors.png")

# Dictionary for choices
choices = {"rock": rock_img, "paper": paper_img, "scissors": scissors_img}

# Labels to display player and computer choices
player_label = tk.Label(root, bg="black")
player_label.pack(side="left", padx=30)

comp_label = tk.Label(root, bg="black")
comp_label.pack(side="right", padx=30)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 20, "bold"), bg="black", fg="cyan")
result_label.pack(pady=20)

# Function to play
def play(player_choice):
    # Display player choice
    player_label.config(image=choices[player_choice])

    # Random computer choice
    comp_choice = random.choice(list(choices.keys()))
    comp_label.config(image=choices[comp_choice])

    # Decide winner
    if player_choice == comp_choice:
        result = "It's a Tie!"
    elif (player_choice == "rock" and comp_choice == "scissors") or \
         (player_choice == "paper" and comp_choice == "rock") or \
         (player_choice == "scissors" and comp_choice == "paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(text=result)

# Buttons
btn_frame = tk.Frame(root, bg="black")
btn_frame.pack(pady=20)

tk.Button(btn_frame, image=rock_img, command=lambda: play("rock")).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, image=paper_img, command=lambda: play("paper")).grid(row=0, column=1, padx=10)
tk.Button(btn_frame, image=scissors_img, command=lambda: play("scissors")).grid(row=0, column=2, padx=10)

root.mainloop()
