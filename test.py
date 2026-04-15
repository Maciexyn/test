import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import subprocess
import threading

commands = [f"python script{i+1}.py" for i in range(50)]  # unlimited


def run_script(command, text_widget):
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        shell=True
    )

    for line in process.stdout:
        text_widget.insert(tk.END, line)
        text_widget.see(tk.END)


def start_process(command, text_widget):
    thread = threading.Thread(target=run_script, args=(command, text_widget))
    thread.daemon = True
    thread.start()


root = tk.Tk()
root.title("2-Column Script Runner")

# --- Canvas + Scroll ---
canvas = tk.Canvas(root)
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

# --- Inner frame ---
frame = tk.Frame(canvas)
window = canvas.create_window((0, 0), window=frame, anchor="nw")

def on_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

frame.bind("<Configure>", on_configure)

def resize_frame(event):
    canvas.itemconfig(window, width=event.width)

canvas.bind("<Configure>", resize_frame)

# --- Mouse wheel ---
def _on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

# --- Create 2-column layout ---
texts = []
for i, cmd in enumerate(commands):
    row = i // 2
    col = i % 2

    txt = ScrolledText(frame, width=60, height=10)
    txt.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

    texts.append(txt)

# Make columns expand equally
frame.grid_columnconfigure(0, weight=1)
frame.grid_columnconfigure(1, weight=1)

# --- Start scripts ---
for cmd, txt in zip(commands, texts):
    start_process(cmd, txt)

root.mainloop()