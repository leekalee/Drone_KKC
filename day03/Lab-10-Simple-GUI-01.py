import tkinter as tk
from djitellopy import Tello

myTello = Tello()

def connect():
    myTello.connect()
    battery = myTello.get_battery()
    status_var.set(f"Connected  |  Battery: {battery}%")

def takeoff():
    myTello.takeoff()
    status_var.set("Takeoff")

def move_up():
    myTello.move_up(30)
    status_var.set("Move Up 30cm")

def move_down():
    myTello.move_down(30)
    status_var.set("Move Down 30cm")

def move_forward():
    myTello.move_forward(50)
    status_var.set("Move Forward 50cm")

def move_back():
    myTello.move_back(50)
    status_var.set("Move Back 50cm")

def move_right():
    myTello.move_right(50)
    status_var.set("Move right 50cm")

def move_left():
    myTello.move_left(50)
    status_var.set("Move left 50cm")

def rotate_clockwise():
    myTello.rotate_clockwise(90)
    status_var.set("Move clockwise")

def rotate_counter_clockwise():
    myTello.rotate_counter_clockwise(90)
    status_var.set("Move counter clockwise")

def land():
    myTello.land()
    status_var.set("Landed")

# ── Window ──────────────────────────────────────────────
root = tk.Tk()
root.title("Tello Drone Controller")
root.geometry("300x600")
root.resizable(False, False)

status_var = tk.StringVar(value="Not connected")

tk.Label(root, text="Simple Tello Drone Controller", font=("Arial", 14, "bold")).pack(pady=10)

tk.Button(root, text="Connect",   width=20, bg="#4CAF50", fg="white", command=connect).pack(pady=4)
tk.Button(root, text="Takeoff",   width=20, bg="#2196F3", fg="white", command=takeoff).pack(pady=4)
tk.Button(root, text="Move Up",   width=20, command=move_up).pack(pady=4)
tk.Button(root, text="Move Down", width=20, command=move_down).pack(pady=4)
tk.Button(root, text="Move forward",   width=20, command=move_forward).pack(pady=4)
tk.Button(root, text="Move back", width=20, command=move_back).pack(pady=4)
tk.Button(root, text="Move right",   width=20, command=move_right).pack(pady=4)
tk.Button(root, text="Move left", width=20, command=move_left).pack(pady=4)
tk.Button(root, text="Move clockwise",   width=20, command=rotate_clockwise).pack(pady=4)
tk.Button(root, text="Move counter clockwise", width=20, command=rotate_counter_clockwise).pack(pady=4)
tk.Button(root, text="Land",      width=20, bg="#f44336", fg="white", command=land).pack(pady=4)

tk.Label(root, textvariable=status_var, font=("Arial", 10), fg="gray").pack(pady=12)

root.mainloop()