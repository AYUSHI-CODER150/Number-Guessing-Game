import tkinter as tk
import random

secret_number = random.randint(1,100)

def check_guess():
    guess=int(entry.get())

    if guess < secret_number:
        result.config(text = "Too Low !Try Again")
    elif guess > secret_number:
        result.config(text = "Too high !Try Again")
    else:
        result.config(text = "Corrrect! You Won !")

#WINDOW
window = tk.Tk()
window.title("Number Guessing Game")
window.geometry("400x300")

#Title
title = tk.Label(
    window,
    text = "Number Guessing Game",
    font= ("Arial", 20)
)
title.pack(pady=20)

#Instructions
instruction = tk.Label(
   window,
   text = "Guess a number between 1 and 100"
)
instruction.pack()

#Input Box
entry = tk.Entry(window)
entry.pack(pady=10)

#Button
button = tk.Button(
    window,
    text="Guess",
    command=check_guess
)
button.pack()

#Result
result=tk.Label(
    window,
    text="",
    font=("Arial",14)
)
result.pack(pady=20)

#Run app
window.mainloop()