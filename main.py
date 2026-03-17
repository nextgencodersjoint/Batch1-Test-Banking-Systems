import tkinter as tk
from tkinter import messagebox
import sqlite3

# --- DATABASE SETUP ---
def init_db():
    conn = sqlite3.connect("rural_bank.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS accounts 
                      (acc_no TEXT PRIMARY KEY, name TEXT, balance REAL)''')
    conn.commit()
    conn.close()

# --- MAIN APPLICATION ---
class BankingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SwiftBank: Batch 1 Project")
        self.root.geometry("400x500")
        init_db()

        # UI Headers
        tk.Label(root, text="VILLAGE DIGITAL BANK", font=("Arial", 16, "bold"), fg="blue").pack(pady=10)

        # Input Fields
        tk.Label(root, text="Account Number:").pack()
        self.ent_acc = tk.Entry(root)
        self.ent_acc.pack()

        tk.Label(root, text="Customer Name (For New Acc):").pack()
        self.ent_name = tk.Entry(root)
        self.ent_name.pack()

        tk.Label(root, text="Amount (₹):").pack()
        self.ent_amt = tk.Entry(root)
        self.ent_amt.pack()

        # Action Buttons
        tk.Button(root, text="Create New Account", command=self.create_account, bg="orange", width=20).pack(pady=5)
        tk.Button(root, text="Check Balance", command=self.check_balance, bg="lightgrey", width=20).pack(pady=5)
        tk.Button(root, text="Deposit Money", command=lambda: self.transaction("deposit"), bg="green", fg="white", width=20).pack(pady=5)
        tk.Button(root, text="Withdraw Money", command=lambda: self.transaction("withdraw"), bg="red", fg="white", width=20).pack(pady=5)

    def create_account(self):
        acc, name = self.ent_acc.get(), self.ent_name.get()
        if acc and name:
            try:
                conn = sqlite3.connect("rural_bank.db")
                cursor = conn.cursor()
                cursor.execute("INSERT INTO accounts VALUES (?, ?, ?)", (acc, name, 0.0))
                conn.commit()
                messagebox.showinfo("Success", f"Account created for {name}")
                conn.close()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Account Number already exists!")
        else:
            messagebox.showwarning("Input Error", "Please fill Account No and Name")

    def check_balance(self):
        acc = self.ent_acc.get()
        conn = sqlite3.connect("rural_bank.db")
        cursor = conn.cursor()
        cursor.execute("SELECT name, balance FROM accounts WHERE acc_no=?", (acc,))
        row = cursor.fetchone()
        if row:
            messagebox.showinfo("Balance", f"Customer: {row[0]}\nBalance: ₹{row[1]}")
        else:
            messagebox.showerror("Error", "Account not found!")
        conn.close()

    def transaction(self, mode):
        acc = self.ent_acc.get()
        try:
            amt = float(self.ent_amt.get())
            conn = sqlite3.connect("rural_bank.db")
            cursor = conn.cursor()
            cursor.execute("SELECT balance FROM accounts WHERE acc_no=?", (acc,))
            row = cursor.fetchone()

            if row:
                current_bal = row[0]
                if mode == "deposit":
                    new_bal = current_bal + amt
                else: # withdraw
                    if amt > current_bal:
                        messagebox.showwarning("Failed", "Insufficient Funds!")
                        return
                    new_bal = current_bal - amt
                
                cursor.execute("UPDATE accounts SET balance=? WHERE acc_no=?", (new_bal, acc))
                conn.commit()
                messagebox.showinfo("Success", f"Transaction Complete! New Balance: ₹{new_bal}")
            else:
                messagebox.showerror("Error", "Account not found!")
            conn.close()
        except ValueError:
            messagebox.showerror("Error", "Enter a valid numeric amount")

if __name__ == "__main__":
    root = tk.Tk()
    app = BankingApp(root)
    root.mainloop()
