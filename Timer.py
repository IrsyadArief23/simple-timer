import tkinter as tk
from PIL import Image, ImageTk
import pygame

root = tk.Tk()
root.title("Timer")

# --- ambil resolusi layar ---
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# tentukan ukuran window (misal setengah layar)
window_width = int(screen_width * 0.6)
window_height = int(screen_height * 0.6)

# posisi window biar center
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.resizable(False, False)

# background polos
root.configure(bg="#131839")

time_left = 0
running = False

# --- fungsi utama ---
def start_countdown():
    global time_left, running
    if not running:
        user_input = entry.get()  # format "mm:ss" atau "120"
        if ":" in user_input:
            m, s = map(int, user_input.split(":"))
            time_left = m * 60 + s
        else:
            time_left = int(user_input)
        entry.delete(0,tk.END)
        running = True
        update_timer()

def alarm():
    pygame.mixer.init()
    pygame.mixer.music.load("assets/s1.mp3")  # bisa .wav atau .mp3
    pygame.mixer.music.play(3)

def update_timer():
    global time_left, running
    if running and time_left > 0:
        minutes = time_left // 60
        seconds = time_left % 60
        timer_label.config(text=f"{minutes:02}:{seconds:02}")
        time_left -= 1
        root.after(1000, update_timer)
    elif time_left == 0 and running:
        timer_label.config(text="TIME UP!")
        alarm()
        running = False

def reset_timer():
    global running, time_left
    running = False
    time_left = 0
    timer_label.config(text="00:00")

#init color
bgk = "#131839"
fgh = "#7e89d1"

# --- judul ---
title_label = tk.Label(root, text="Count Your Time",font=("Dreaming", 40),bg="#131839", fg="#7e89d1")
title_label.place(relx=0.5, rely=0.15, anchor="center")

# --- entry untuk input waktu ---
entry = tk.Entry(root, font=("Arial", 20),width=7, justify="center", bg = bgk, fg = fgh)
entry.place(relx=0.455, rely=0.5267, anchor="center")

# --- text input waktu ---
te = tk.Label(root, text="Mau berapa detik?", font=("Dreaming", 20), justify="center", bg = bgk, fg = "#7e89d1")
te.place(relx=0.24, rely=0.5267, anchor="center")

# --- label timer ---
timer_label = tk.Label(root, text="00:00",font=("Comic Sans", 48),bg = bgk, fg="#7e89d1")
timer_label.place(relx=0.5, rely=0.3, anchor="center")

# --- tombol start ---
start_img = Image.open("assets/start.png").resize((200, 50))
start_photo = ImageTk.PhotoImage(start_img)
btn_start = tk.Button(root, image=start_photo,command=start_countdown, border=0)
btn_start.place(relx=0.35, rely=0.7, anchor="center")

# --- tombol reset ---
reset_img = Image.open("assets/res.png").resize((200, 50))
reset_photo = ImageTk.PhotoImage(reset_img)
btn_reset = tk.Button(root, image=reset_photo,command=reset_timer, border=0)
btn_reset.place(relx=0.7, rely=0.7, anchor="center")

root.mainloop()
