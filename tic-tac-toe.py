import tkinter as tk
from tkinter import messagebox, ttk

# --- Functions ---
def start_game():
    global player_x, player_o, player_x_symbol, player_o_symbol, current_player, winner, score_x, score_o

    player_x = entry_p1.get() or "Player 1"
    player_o = entry_p2.get() or "Player 2"
    player_x_symbol = combo_p1.get() or "❌"
    player_o_symbol = combo_p2.get() or "⭕"

    if player_x_symbol == player_o_symbol:
        messagebox.showwarning("Symbol Conflict", "⚠️ Both players chose the same symbol! Resetting to ❌ and ⭕.")
        player_x_symbol, player_o_symbol = "❌", "⭕"

    setup_frame.destroy()
    create_game_board()

    current_player = player_x_symbol
    winner = False
    score_x = 0
    score_o = 0
    update_scoreboard()
    start_timer()
    label.config(text=f"{player_x}'s Turn ({player_x_symbol})")


def check_winner():
    global winner, score_x, score_o
    winning_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for combo in winning_combos:
        if (buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != ""):
            for i in combo:
                buttons[i].config(bg="#4CAF50", fg="white")
            winner = True

            if buttons[combo[0]]["text"] == player_x_symbol:
                score_x += 1
                champ = player_x
            else:
                score_o += 1
                champ = player_o

            update_scoreboard()
            stop_timer()

            if score_x == 2:
                messagebox.showinfo("🏆 Champion", f"🎉 Congratulations {player_x}!\nYou are the Champion! 🥳")
                reset_match()
            elif score_o == 2:
                messagebox.showinfo("🏆 Champion", f"🎉 Congratulations {player_o}!\nYou are the Champion! 🥳")
                reset_match()
            else:
                if messagebox.askyesno("Round Over", f"🎉 {champ} wins this round!\n\nPlay next round?"):
                    restart_game()
                else:
                    root.quit()
            return

    if all(button["text"] != "" for button in buttons) and not winner:
        winner = True
        stop_timer()
        if messagebox.askyesno("Draw", "😅 It's a Draw!\n\nPlay next round?"):
            restart_game()
        else:
            root.quit()


def button_click(index):
    global winner, current_player
    if winner:
        messagebox.showwarning("Game Over", "⚠️ Round ended! Please restart.")
        return

    if buttons[index]["text"] == "":
        buttons[index]["text"] = current_player
        check_winner()
        if not winner:
            toggle_player()
    else:
        messagebox.showerror("Invalid Move", "❌ This cell is already taken!")


def toggle_player():
    global current_player
    current_player = player_x_symbol if current_player == player_o_symbol else player_o_symbol
    label.config(text=f"{get_player_name(current_player)}'s Turn ({current_player})")
    start_timer()


def restart_game():
    global current_player, winner
    current_player = player_x_symbol
    winner = False
    label.config(text=f"{get_player_name(current_player)}'s Turn ({current_player})")
    for btn in buttons:
        btn.config(text="", bg="#2E4053", fg="white")
    start_timer()


def reset_match():
    global score_x, score_o
    score_x = 0
    score_o = 0
    update_scoreboard()
    restart_game()


def update_scoreboard():
    score_label.config(
        text=f"⭐ Scoreboard → {player_x} ({player_x_symbol}): {score_x}   |   {player_o} ({player_o_symbol}): {score_o}"
    )


def get_player_name(symbol):
    return player_x if symbol == player_x_symbol else player_o


# --- Timer Functions ---
def start_timer():
    global timer_count, timer_id
    stop_timer()  # stop any running timer
    timer_count = 3
    update_timer()


def update_timer():
    global timer_count, timer_id
    timer_label.config(text=f"⏳ {timer_count}s left")
    if timer_count > 0:
        timer_count -= 1
        timer_id = root.after(1000, update_timer)
    else:
        toggle_player()  # auto switch turn


def stop_timer():
    global timer_id
    if timer_id:
        root.after_cancel(timer_id)
        timer_id = None


def create_game_board():
    global buttons, label, score_label, restart_btn, timer_label
    buttons = [
        tk.Button(
            root, text="", font=("Helvetica", 24, "bold"), width=6, height=2,
            bg="#2E4053", fg="white", activebackground="#34495E", activeforeground="yellow",
            relief="flat", command=lambda i=i: button_click(i)
        ) for i in range(9)
    ]

    for i, button in enumerate(buttons):
        button.grid(row=i // 3, column=i % 3, padx=5, pady=5)

    label = tk.Label(root, text="", font=("Helvetica", 16, "bold"), bg="#1C2833", fg="white")
    label.grid(row=3, column=0, columnspan=3, pady=10)

    timer_label = tk.Label(root, text="", font=("Helvetica", 14, "bold"), bg="#1C2833", fg="orange")
    timer_label.grid(row=4, column=0, columnspan=3, pady=5)

    score_label = tk.Label(root, text="", font=("Helvetica", 14, "bold"), bg="#1C2833", fg="gold")
    score_label.grid(row=5, column=0, columnspan=3, pady=5)

    restart_btn = tk.Button(root, text="🔄 Restart Round", font=("Helvetica", 14, "bold"),
                            bg="#117A65", fg="white", activebackground="#148F77",
                            activeforeground="yellow", relief="flat", command=restart_game)
    restart_btn.grid(row=6, column=0, columnspan=3, pady=10)


# --- UI Setup ---
root = tk.Tk()
root.title("Tic-Tac-Toe with Emoji Picker + Timer")
root.config(bg="#1C2833")

setup_frame = tk.Frame(root, bg="#1C2833")
setup_frame.grid(row=0, column=0, columnspan=3, pady=50)

tk.Label(setup_frame, text="Player 1 Name:", font=("Helvetica", 14), bg="#1C2833", fg="white").grid(row=0, column=0, padx=5, pady=5)
entry_p1 = tk.Entry(setup_frame, font=("Helvetica", 14))
entry_p1.grid(row=0, column=1, padx=5, pady=5)

tk.Label(setup_frame, text="Choose Symbol:", font=("Helvetica", 14), bg="#1C2833", fg="white").grid(row=0, column=2, padx=5, pady=5)
combo_p1 = ttk.Combobox(setup_frame, font=("Helvetica", 14), values=["❌", "⭕", "🔥", "⚡", "🍎", "🍌", "🐍", "🌟", "💎", "🎯"])
combo_p1.grid(row=0, column=3, padx=5, pady=5)

tk.Label(setup_frame, text="Player 2 Name:", font=("Helvetica", 14), bg="#1C2833", fg="white").grid(row=1, column=0, padx=5, pady=5)
entry_p2 = tk.Entry(setup_frame, font=("Helvetica", 14))
entry_p2.grid(row=1, column=1, padx=5, pady=5)

tk.Label(setup_frame, text="Choose Symbol:", font=("Helvetica", 14), bg="#1C2833", fg="white").grid(row=1, column=2, padx=5, pady=5)
combo_p2 = ttk.Combobox(setup_frame, font=("Helvetica", 14), values=["❌", "⭕", "🔥", "⚡", "🍎", "🍌", "🐍", "🌟", "💎", "🎯"])
combo_p2.grid(row=1, column=3, padx=5, pady=5)

start_btn = tk.Button(setup_frame, text="▶️ Start Game", font=("Helvetica", 14, "bold"),
                      bg="#117A65", fg="white", activebackground="#148F77",
                      activeforeground="yellow", relief="flat", command=start_game)
start_btn.grid(row=2, column=0, columnspan=4, pady=20)

# Timer control vars
timer_id = None
timer_count = 3

root.mainloop()
