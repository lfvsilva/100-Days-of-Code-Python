from tkinter import *
from tkinter import messagebox
from password_generator import generate_password
import pyperclip

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def create_password():
    generated_pass = generate_password()
    pyperclip.copy(generated_pass)
    password_input.delete(0, END)
    password_input.insert(0, generated_pass)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

    website = website_input.get().strip()
    email = email_input.get().strip()
    password = password_input.get().strip()

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showerror(title="Oops", message="Please don't leave any fields empty!")
    else:
        is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered: \nEmail: {email} "
                                                        f"\nPassword: {password} \nIs it ok to save?")

        if is_ok:
            with open("Intermediate/Day 29 - Password Manager/data.txt", mode="a") as data_file:
                data_file.write(f"{website} | {email} | {password}\n")
            website_input.delete(0, END)
            password_input.delete(0, END)
            email_input.delete(0, END)
            email_input.insert(0, "lucas.silva@dummy.com")
    

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=30, pady=30)

canvas = Canvas(width=200, height=200, highlightthickness=0,)
lock_img = PhotoImage(file="Intermediate/Day 29 - Password Manager/logo.png")
canvas.create_image(100, 112, image=lock_img)
canvas.grid(row=0, column=1)


# Website Label
website_label = Label(text="Website:")
website_label.grid(row=1, column=0, sticky="e", padx=(0, 10))

# Email/Username Label
email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0, sticky="e", padx=(0, 10))

# Password Label
password_label = Label(text="Password:")
password_label.grid(row=3, column=0, sticky="e", padx=(0, 10))

# Generate Password Button
generate_button = Button(text="Generate Password", command=create_password)
generate_button.grid(row=3, column=2, sticky="ew", padx=(5, 0))

# Add Button
add_button = Button(text="Add", width=36, command=save)
add_button.grid(row=4, column=1, columnspan=2, sticky="ew", pady=(5, 0))

# Website Input
website_input = Entry(width=35)
website_input.grid(row=1, column=1, columnspan=2, sticky="ew")
website_input.focus()

# Email/Username Input
email_input = Entry(width=35)
email_input.grid(row=2, column=1, columnspan=2, sticky="ew")
email_input.insert(0, "lucas.silva@dummy.com")

# Password Input
password_input = Entry(width=21)
password_input.grid(row=3, column=1, sticky="ew")



window.mainloop()