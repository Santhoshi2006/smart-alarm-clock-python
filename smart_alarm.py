import tkinter as tk
from datetime import datetime
import time
import winsound
import threading

alarms = []
alarm_running = False

# Live clock function
def update_clock():
    current_time = datetime.now().strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    window.after(1000, update_clock)

# Add alarm
def add_alarm():
    alarm_time = entry.get()
    alarms.append(alarm_time)
    alarm_list.insert(tk.END, alarm_time)
    entry.delete(0, tk.END)
    status_label.config(text="✔ Alarm Added")

# Start alarm checking
def start_alarm():
    global alarm_running
    alarm_running = True

    def check_alarm():
        global alarm_running
        while alarm_running:
            current_time = datetime.now().strftime("%H:%M:%S")

            for alarm in alarms:
                if current_time == alarm:
                    status_label.config(text="🔔 Alarm Ringing!")
                    winsound.PlaySound("alarm.wav", winsound.SND_FILENAME)

            time.sleep(1)

    threading.Thread(target=check_alarm).start()

# Stop alarm
def stop_alarm():
    global alarm_running
    alarm_running = False
    winsound.PlaySound(None, winsound.SND_PURGE)
    status_label.config(text="Alarm Stopped")

# Main window
window = tk.Tk()
window.title("Smart Alarm Clock")
window.geometry("400x450")
window.configure(bg="#2c3e50")

# Title
title = tk.Label(window,
                 text="⏰ Smart Alarm Clock",
                 font=("Arial", 18, "bold"),
                 bg="#2c3e50",
                 fg="white")
title.pack(pady=10)

# Digital Clock
clock_label = tk.Label(window,
                       font=("Arial", 26, "bold"),
                       bg="#2c3e50",
                       fg="yellow")
clock_label.pack()

# Alarm Input Label
label = tk.Label(window,
                 text="Enter Alarm Time (HH:MM:SS)",
                 font=("Arial", 11),
                 bg="#2c3e50",
                 fg="white")
label.pack(pady=10)

# Alarm Input Box
entry = tk.Entry(window, width=20, font=("Arial", 12))
entry.pack()

# Add Alarm Button
add_button = tk.Button(window,
                       text="Add Alarm",
                       command=add_alarm,
                       bg="#27ae60",
                       fg="white",
                       width=15)
add_button.pack(pady=6)

# Start Alarm Button
start_button = tk.Button(window,
                         text="Start Alarm",
                         command=start_alarm,
                         bg="#2980b9",
                         fg="white",
                         width=15)
start_button.pack(pady=6)

# Stop Alarm Button
stop_button = tk.Button(window,
                        text="Stop Alarm",
                        command=stop_alarm,
                        bg="#c0392b",
                        fg="white",
                        width=15)
stop_button.pack(pady=6)

# Alarm List Title
list_title = tk.Label(window,
                      text="Alarms Added",
                      font=("Arial", 12, "bold"),
                      bg="#2c3e50",
                      fg="white")
list_title.pack(pady=8)

# Alarm List Box
alarm_list = tk.Listbox(window,
                        width=25,
                        height=6,
                        font=("Arial", 11))
alarm_list.pack()

# Status Label
status_label = tk.Label(window,
                        text="",
                        bg="#2c3e50",
                        fg="white",
                        font=("Arial", 10))
status_label.pack(pady=10)

# Start live clock
update_clock()

# Run program
window.mainloop()