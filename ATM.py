import tkinter as tk
from tkinter import messagebox

ACCOUNT_NAME = "FUUAST"
ACCOUNT_PIN = "151119"
amount = 0  

username_entry = None
pin_entry = None
deposit_entry = None
withdraw_entry = None

def clear_screen():
    for w in root.winfo_children():
        w.destroy()

def login_screen():
    global username_entry, pin_entry
    clear_screen()

    tk.Label(root, text="🏦 ATM Machine Login", font=("Arial", 18, "bold"), bg=BG).pack(pady=20)

    tk.Label(root, text="Account Name:", font=("Arial", 12), bg=BG).pack(pady=5)
    username_entry = tk.Entry(root, font=("Arial", 12), justify="center")
    username_entry.pack(pady=5)
    username_entry.focus_set()

    tk.Label(root, text="PIN:", font=("Arial", 12), bg=BG).pack(pady=5)
    pin_entry = tk.Entry(root, font=("Arial", 12), show="*", justify="center")
    pin_entry.pack(pady=5)

    tk.Button(root, text="Login", font=("Arial", 12, "bold"),
              bg="#4CAF50", fg="white", width=15, command=login).pack(pady=18)

def login():
    uname = username_entry.get().strip()
    upin = pin_entry.get().strip()

    if uname.upper() == ACCOUNT_NAME.upper() and upin == ACCOUNT_PIN:
        main_menu()
    else:
        messagebox.showerror("Login Failed", "❌ Incorrect account name or PIN. Please try again.")

def main_menu():
    clear_screen()
    tk.Label(root, text="💳 Welcome to ATM Machine", font=("Arial", 16, "bold"), bg=BG).pack(pady=18)

    tk.Button(root, text="1. Deposit", font=("Arial", 12), width=22, command=deposit_screen).pack(pady=8)
    tk.Button(root, text="2. Withdraw", font=("Arial", 12), width=22, command=withdraw_screen).pack(pady=8)
    tk.Button(root, text="3. Check Balance", font=("Arial", 12), width=22, command=check_balance).pack(pady=8)
    tk.Button(root, text="4. Information", font=("Arial", 12), width=22, command=account_info).pack(pady=8)
    tk.Button(root, text="5. Exit", font=("Arial", 12), width=22, bg="red", fg="white", command=on_exit).pack(pady=12)

def deposit_screen():
    global deposit_entry
    clear_screen()
    tk.Label(root, text="💰 Deposit", font=("Arial", 16, "bold"), bg=BG).pack(pady=18)

    deposit_entry = tk.Entry(root, font=("Arial", 14), justify="center")
    deposit_entry.pack(pady=8)
    deposit_entry.focus_set()

    tk.Button(root, text="Deposit", font=("Arial", 12), bg="#4CAF50", fg="white", width=14, command=deposit).pack(pady=10)
    tk.Button(root, text="Back", font=("Arial", 12), width=10, command=main_menu).pack()

def deposit():
    global amount
    val = deposit_entry.get().strip()
    try:
        x = int(val)
        if x <= 0:
            raise ValueError
    except Exception:
        messagebox.showerror("Invalid input", "Please enter a positive integer amount.")
        return

    amount += x
    messagebox.showinfo("Success", f"✅ Deposited {x} successfully.\nCurrent balance: {amount} 💲")
    main_menu()

def withdraw_screen():
    global withdraw_entry
    clear_screen()
    tk.Label(root, text="💵 Withdraw", font=("Arial", 16, "bold"), bg=BG).pack(pady=18)

    withdraw_entry = tk.Entry(root, font=("Arial", 14), justify="center")
    withdraw_entry.pack(pady=8)
    withdraw_entry.focus_set()

    tk.Button(root, text="Withdraw", font=("Arial", 12), bg="#FF9800", fg="white", width=14, command=withdraw).pack(pady=10)
    tk.Button(root, text="Back", font=("Arial", 12), width=10, command=main_menu).pack()

def withdraw():
    global amount
    val = withdraw_entry.get().strip()
    try:
        x = int(val)
        if x <= 0:
            raise ValueError
    except Exception:
        messagebox.showerror("Invalid input", "Please enter a positive integer amount.")
        return

    if x > amount:
        messagebox.showwarning("Insufficient Balance", f"❌ You only have {amount} 💲")
    else:
        amount -= x
        messagebox.showinfo("Success", f"✅ Withdrawn {x} successfully.\nRemaining balance: {amount} 💲")
    main_menu()

def check_balance():
    messagebox.showinfo("Balance", f"💲 Your current balance is: {amount}")

def account_info():
    messagebox.showinfo("Account Info", f"🏦 Bank: HBL\n👤 Account Name: {ACCOUNT_NAME}\n💲 Balance: {amount}")

def on_exit():
    if messagebox.askyesno("Exit", "Do you really want to exit?"):
        root.destroy()

BG = "#f4f4f4"
root = tk.Tk()
root.title("ATM Machine - HBL")
root.geometry("450x420")
root.resizable(False, False)
root.configure(bg=BG)

login_screen()
root.mainloop()