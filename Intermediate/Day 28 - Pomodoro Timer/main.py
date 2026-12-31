from tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global reps
    if reps > 0:
        window.after_cancel(timer)
        check_marks.config(text="")
        timer_label.config(text="Timer")
        canvas.itemconfig(timer_text, text="00:00")
        reps = 0
    

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    work_sec = int(WORK_MIN * 60)
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60
    reps += 1
    if reps % 2 != 0:
        timer_label.config(text="Work", fg=GREEN)
        count_down(work_sec)
    elif reps == 8:
        timer_label.config(text="Break", fg=RED)
        count_down(long_break_sec)
    else:
        timer_label.config(text="Break", fg=PINK)
        count_down(short_break_sec)
        
    

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_minutes, count_seconds = divmod(count, 60)
    canvas.itemconfig(timer_text, text=f"{count_minutes:02d}:{count_seconds:02d}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count-1)
    else:
        quantity = reps // 2
        check_marks.config(text="✓"*quantity)
        start_timer()
        


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.minsize(width=50, height=30)
window.config(padx=100, pady=50, bg=YELLOW)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="Intermediate/Day 28 - Pomodoro Timer/tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(row=1, column=1)


# Timer Label
timer_label = Label(text="Timer", font=(FONT_NAME, 30, "normal"),bg=YELLOW, fg=GREEN)
timer_label.grid(row=0, column=1)

# Start Button
start_button = Button(text="Start", command=start_timer)
start_button.grid(row=2, column=0)

# Reset Button
reset_button = Button(text="Reset", command=reset_timer)
reset_button.grid(row=2, column=2)

# Check Marks
check_marks = Label(bg=YELLOW, fg=GREEN)
check_marks.grid(row=3, column=1)



window.mainloop()