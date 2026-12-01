import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title("Click Mania Game")
root.geometry("600x650")
root.configure(bg="#EDE7F6")
root.resizable(True, True)

colors = ["#FF0000", "#0000FF", "#00AA00", "#FFFF00", "#FF8800", "#9900CC", "#FF69B4", "#00CCCC"]
color_list = []
buttons = []
score = 0
moves = 0
matched = 0
time_left = 60
first = None
second = None
game_started = False
locked = False
timer_id = None

tk.Label(root, text="CLICK MANIA", font=("Arial", 28, "bold"), bg="#EDE7F6", fg="#512DA8").pack(pady=15)

info = tk.Frame(root, bg="#EDE7F6")
info.pack(pady=10)

score_label = tk.Label(info, text="Score: 0", font=("Arial", 13, "bold"), bg="#EDE7F6", fg="#008000")
score_label.grid(row=0, column=0, padx=20)

moves_label = tk.Label(info, text="Moves: 0", font=("Arial", 13, "bold"), bg="#EDE7F6", fg="#512DA8")
moves_label.grid(row=0, column=1, padx=20)

time_label = tk.Label(info, text="Time: 60", font=("Arial", 13, "bold"), bg="#EDE7F6", fg="#E53935")
time_label.grid(row=0, column=2, padx=20)

board = tk.Frame(root, bg="#D1C4E9", padx=8, pady=8)
board.pack(pady=15)

def create_tiles():
    global color_list, buttons
    for widget in board.winfo_children():
        widget.destroy()
    buttons = []
    color_list = colors * 2
    random.shuffle(color_list)
    for i in range(16):
        row = i // 4
        col = i % 4
        btn = tk.Button(board, bg="#2977B6", activebackground="#7592CD", width=10, height=4, relief="raised", bd=4, cursor="hand2", command=lambda i=i: select_tile(i))
        btn.grid(row=row, column=col, padx=5, pady=5)
        buttons.append(btn)

status = tk.Label(root, text="Press START GAME to begin!", font=("Arial", 12, "bold"), bg="#EDE7F6", fg="#2977B6")
status.pack(pady=10)

def update_score():
    score_label.config(text=f"Score: {score}")
    moves_label.config(text=f"Moves: {moves}")

def select_tile(index):
    global first, second, moves, locked
    if not game_started or locked:
        return
    if index == first or buttons[index]["state"] == "disabled":
        return
    buttons[index].config(bg=color_list[index])
    if first is None:
        first = index
    else:
        second = index
        moves += 1
        locked = True
        update_score()
        root.after(700, check_pair)

def check_pair():
    global first, second, matched, score, locked
    if color_list[first] == color_list[second]:
        buttons[first].config(state="disabled")
        buttons[second].config(state="disabled")
        matched += 1
        score += 10
        status.config(text="Correct Match! +10 Points")
    else:
        buttons[first].config(bg="#2977B6")
        buttons[second].config(bg="#2977B6")
        score = max(0, score - 2)
        status.config(text="Try Again!")
    first = None
    second = None
    locked = False
    update_score()
    if matched == 8:
        end_game("Congratulations! You matched all colors!")

def countdown():
    global time_left, timer_id
    if not game_started:
        return
    time_label.config(text=f"Time: {time_left}")
    if time_left <= 0:
        end_game("Time is over!")
    else:
        time_left -= 1
        timer_id = root.after(1000, countdown)

def end_game(message):
    global game_started, locked, timer_id
    game_started = False
    locked = True
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None
    start_button.config(state="normal")
    status.config(text=message)
    messagebox.showinfo("Game Over", f"{message}\n\nScore: {score}\nMoves: {moves}")

def start_game():
    global score, moves, matched, time_left, first, second
    global game_started, locked, timer_id
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None
    score = 0
    moves = 0
    matched = 0
    time_left = 60
    first = None
    second = None
    locked = False
    game_started = True
    update_score()
    time_label.config(text="Time: 60")
    status.config(text="Find all 8 matching color pairs!")
    create_tiles()
    start_button.config(state="disabled")
    countdown()

start_button = tk.Button(root, text="START GAME", font=("Arial", 14, "bold"), bg="#512DA8", fg="white", activebackground="#311B92", activeforeground="white", relief="flat", padx=30, pady=10, cursor="hand2", command=start_game)
start_button.pack(pady=15)

create_tiles()
root.mainloop()
