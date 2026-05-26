import tkinter as tk      # GUI window banane ke liye
from time import strftime # Current time lene ke liye

# Main window create kar raha hai
root = tk.Tk()

# Window title
root.title("Floating Clock")

# Window ko hamesha sabke upar rakhega
root.attributes("-topmost", True)

# Window ka background color
root.configure(bg="black")

# Window size (Width x Height)
root.geometry("280x80")

# Border remove karega
root.overrideredirect(True)

# Time show karne ke liye label
clock_label = tk.Label(
    root,
    font=("Segoe UI", 28, "bold"),  # Font style
    bg="black",                     # Background color
    fg="cyan"                       # Text color
)

# Label ko center me rakho
clock_label.pack(expand=True)

# Time update function
def update_time():
    current_time = strftime("%H:%M:%S") # Hour:Minute:Second
    clock_label.config(text=current_time)
    clock_label.after(1000, update_time) # 1 second baad dobara run

# Window drag karne ke liye
def start_move(event):
    root.x = event.x
    root.y = event.y

def move_window(event):
    deltax = event.x - root.x
    deltay = event.y - root.y
    x = root.winfo_x() + deltax
    y = root.winfo_y() + deltay
    root.geometry(f"+{x}+{y}")

# Mouse drag events
root.bind("<Button-1>", start_move)
root.bind("<B1-Motion>", move_window)

# Clock start
update_time()

# Program run
root.mainloop()