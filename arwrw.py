import tkinter as tk

# ==========================================
# 💌 YOUR CUSTOM LETTER
# ==========================================
MESSAGE_TEXT = (
    "dear roro,\n\n"
    "i love you so much hope you feel happy while seeing that "
    "and i knew that you love any letter , feels happy and loved "
    "so that's a small thing to you hope you like it i didn't type "
    "anything from chatgpt walahi i did with the code only , "
    "wait for more lovely codes honey :)\n\n"
    "your bsf who loves you:\n"
    "abdelrhman"
)
# ==========================================

def open_envelope(event):
    global is_open, letter_move_count
    
    # Check if the envelope is closed
    if not is_open:
        is_open = True
        
        # Hide the closed flap and the heart, and show the open flap
        canvas.itemconfig("closed_flap", state="hidden")
        canvas.itemconfig("open_flap", state="normal")
        
        # Change the instruction text
        canvas.itemconfig("instruction", text="Here is your message!")
        
        # Start the animation to slide the letter up
        animate_letter()

def animate_letter():
    global letter_move_count
    # Controls how far up the letter moves
    if letter_move_count < 80:  
        canvas.move("letter", 0, -2) # Move the letter up by 2 pixels
        letter_move_count += 1
        root.after(20, animate_letter) # Repeat every 20 milliseconds

# --- Setup the Main Window ---
root = tk.Tk()
root.title("A Letter For You!")
root.geometry("600x600")
root.configure(bg="#ffe6e6") # Cute pastel pink background

canvas = tk.Canvas(root, width=600, height=600, bg="#ffe6e6", highlightthickness=0)
canvas.pack()

is_open = False
letter_move_count = 0

# --- Draw the Shapes (Order matters for layering!) ---

# 1. Back of the envelope (Darker pink)
canvas.create_rectangle(150, 250, 450, 450, fill="#e5989b", outline="#b56576", width=2)

# 2. Open Flap (Pointing up, hidden initially)
# Drawn BEFORE the letter so the letter slides perfectly in front of it!
canvas.create_polygon(150, 250, 450, 250, 300, 140, fill="#ffb4a2", outline="#b56576", width=2, state="hidden", tags="open_flap")

# 3. The Letter (Starts hidden inside)
canvas.create_rectangle(160, 260, 440, 440, fill="#ffffff", outline="#d3d3d3", tags="letter")
# Notice width=260: This forces your text to automatically wrap so it stays on the paper!
canvas.create_text(300, 350, text=MESSAGE_TEXT, font=("Helvetica", 10, "bold"), fill="#6d6875", justify="center", width=260, tags="letter")

# 4. Front body of the envelope
# Drawn AFTER the letter so it covers the bottom half of the paper
canvas.create_polygon(150, 250, 150, 450, 450, 450, 450, 250, 300, 360, fill="#ffb4a2", outline="#b56576", width=2)

# 5. Closed Flap (Pointing down, visible initially)
canvas.create_polygon(150, 250, 450, 250, 300, 360, fill="#ffcdb2", outline="#b56576", width=2, tags="closed_flap")

# 6. Black heart sticker to seal the envelope (Centered properly)
canvas.create_text(300, 350, text="🖤", font=("Helvetica", 30), tags="closed_flap")

# 7. Instruction text at the bottom
canvas.create_text(300, 500, text="Click the envelope to open it!", font=("Helvetica", 14, "italic"), fill="#b56576", tags="instruction")

# --- Make it Interactive ---
canvas.bind("<Button-1>", open_envelope)

# Start the application
root.mainloop()