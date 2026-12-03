import json
import os
import random
import string
import tkinter as tk
from tkinter import ttk, messagebox

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
MAX_DEPOSIT = 10000


# ---------------------------------------------------------------------------
# Backend (same data format as your original data.json)
# ---------------------------------------------------------------------------
class Bank:
    data = []

    @classmethod
    def load(cls):
        try:
            with open(DB_FILE, "r") as fs:
                cls.data = json.loads(fs.read())
        except FileNotFoundError:
            cls.data = []
        except Exception as err:
            messagebox.showerror("Error", f"Could not read data file:\n{err}")
            cls.data = []

    @classmethod
    def save(cls):
        with open(DB_FILE, "w") as fs:
            fs.write(json.dumps(cls.data, indent=2))

    @staticmethod
    def generate_account_no():
        while True:
            digits = random.choices(string.digits, k=3)
            alpha = random.choices(string.ascii_letters, k=2)
            special = random.choices("!@#$%^&*()", k=2)
            chars = digits + alpha + special
            random.shuffle(chars)
            acc = "".join(chars)
            if not any(u["accountNo."] == acc for u in Bank.data):
                return acc

    @classmethod
    def find_user(cls, account_no, pin):
        pin = pin.strip()
        for u in cls.data:
            if u["accountNo."] == account_no.strip() and str(u["pin"]).zfill(4) == pin.zfill(4):
                return u
        return None

    # Each action returns (success, message)
    @classmethod
    def create_account(cls, name, age, contact, email, pin):
        if not name.strip():
            return False, "Name cannot be empty."
        if not age.isdigit() or int(age) < 18:
            return False, "You must be 18 or older (enter a valid age)."
        if not contact.isdigit():
            return False, "Contact must contain digits only."
        if "@" not in email:
            return False, "Enter a valid email ID."
        if not (pin.isdigit() and len(pin) == 4):
            return False, "PIN must be exactly 4 digits."

        info = {
            "name": name.strip(),
            "age": int(age),
            "contact": int(contact),
            "email": email.strip(),
            "pin": int(pin),
            "accountNo.": cls.generate_account_no(),
            "balance": 0,
        }
        cls.data.append(info)
        cls.save()
        return True, info

    @classmethod
    def deposit(cls, acc, pin, amount):
        user = cls.find_user(acc, pin)
        if not user:
            return False, "No such user exists."
        if not amount.isdigit() or int(amount) <= 0:
            return False, "Enter a valid positive amount."
        amount = int(amount)
        if amount > MAX_DEPOSIT:
            return False, f"Sorry, you can deposit at most {MAX_DEPOSIT} at a time."
        user["balance"] += amount
        cls.save()
        return True, f"Money deposited successfully.\nNew balance: {user['balance']}"

    @classmethod
    def withdraw(cls, acc, pin, amount):
        user = cls.find_user(acc, pin)
        if not user:
            return False, "No such user exists."
        if not amount.isdigit() or int(amount) <= 0:
            return False, "Enter a valid positive amount."
        amount = int(amount)
        if user["balance"] < amount:
            return False, "Insufficient funds."
        user["balance"] -= amount
        cls.save()
        return True, f"Money withdrawn successfully.\nNew balance: {user['balance']}"

    @classmethod
    def update_details(cls, acc, pin, name, new_pin, age, email, contact):
        user = cls.find_user(acc, pin)
        if not user:
            return False, "No such user exists."
        if age and (not age.isdigit() or int(age) < 18):
            return False, "Age must be a number, 18 or older."
        if contact and not contact.isdigit():
            return False, "Contact must contain digits only."
        if email and "@" not in email:
            return False, "Enter a valid email ID."
        if new_pin and not (new_pin.isdigit() and len(new_pin) == 4):
            return False, "New PIN must be exactly 4 digits."

        if name:
            user["name"] = name
        if new_pin:
            user["pin"] = int(new_pin)
        if age:
            user["age"] = int(age)
        if email:
            user["email"] = email
        if contact:
            user["contact"] = int(contact)
        cls.save()
        return True, "Details updated successfully."

    @classmethod
    def delete(cls, acc, pin):
        user = cls.find_user(acc, pin)
        if not user:
            return False, "No such user exists."
        cls.data.remove(user)
        cls.save()
        return True, "User deleted successfully."


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
class BankApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Bank Management System")
        self.geometry("520x560")
        self.minsize(480, 520)

        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Title.TLabel", font=("Segoe UI", 16, "bold"))
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)

        ttk.Label(self, text="Bank Management System", style="Title.TLabel").pack(pady=(14, 6))

        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        self.build_create(self._tab(nb, "Create"))
        self.build_deposit(self._tab(nb, "Deposit"))
        self.build_withdraw(self._tab(nb, "Withdraw"))
        self.build_details(self._tab(nb, "Details"))
        self.build_update(self._tab(nb, "Update"))
        self.build_delete(self._tab(nb, "Delete"))

    # ---- helpers ----
    @staticmethod
    def _tab(nb, text):
        frame = ttk.Frame(nb, padding=18)
        frame.columnconfigure(1, weight=1)
        nb.add(frame, text=text)
        return frame

    @staticmethod
    def _field(parent, row, label, show=None):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=6, padx=(0, 12))
        entry = ttk.Entry(parent, show=show)
        entry.grid(row=row, column=1, sticky="ew", pady=6)
        return entry

    @staticmethod
    def _clear(*entries):
        for e in entries:
            e.delete(0, tk.END)

    @staticmethod
    def _report(ok, msg):
        (messagebox.showinfo if ok else messagebox.showerror)("Success" if ok else "Error", msg)

    # ---- tabs ----
    def build_create(self, f):
        name = self._field(f, 0, "Name")
        age = self._field(f, 1, "Age")
        contact = self._field(f, 2, "Contact")
        email = self._field(f, 3, "Email ID")
        pin = self._field(f, 4, "4-digit PIN", show="*")

        def submit():
            ok, res = Bank.create_account(name.get(), age.get(), contact.get(), email.get(), pin.get())
            if ok:
                msg = "Bank account created successfully!\n\n" + "\n".join(f"{k} : {v}" for k, v in res.items())
                messagebox.showinfo("Success", msg + "\n\nNote down your account number.")
                self._clear(name, age, contact, email, pin)
            else:
                messagebox.showerror("Error", res)

        ttk.Button(f, text="Create Account", command=submit).grid(row=5, column=0, columnspan=2, pady=20)

    def _auth_amount_tab(self, f, button_text, action):
        acc = self._field(f, 0, "Account No.")
        pin = self._field(f, 1, "PIN", show="*")
        amt = self._field(f, 2, "Amount")

        def submit():
            ok, msg = action(acc.get(), pin.get(), amt.get())
            self._report(ok, msg)
            if ok:
                self._clear(amt)

        ttk.Button(f, text=button_text, command=submit).grid(row=3, column=0, columnspan=2, pady=20)

    def build_deposit(self, f):
        self._auth_amount_tab(f, "Deposit", Bank.deposit)

    def build_withdraw(self, f):
        self._auth_amount_tab(f, "Withdraw", Bank.withdraw)

    def build_details(self, f):
        acc = self._field(f, 0, "Account No.")
        pin = self._field(f, 1, "PIN", show="*")
        out = tk.Text(f, height=10, state="disabled", font=("Consolas", 10), relief="flat", bg="#f3f3f3")
        out.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=(10, 0))
        f.rowconfigure(3, weight=1)

        def show():
            user = Bank.find_user(acc.get(), pin.get())
            out.config(state="normal")
            out.delete("1.0", tk.END)
            if not user:
                out.config(state="disabled")
                messagebox.showerror("Error", "No such user exists.")
                return
            for k, v in user.items():
                out.insert(tk.END, f"{k:<12} -> {v}\n")
            out.config(state="disabled")

        ttk.Button(f, text="Show Details", command=show).grid(row=2, column=0, columnspan=2, pady=14)

    def build_update(self, f):
        acc = self._field(f, 0, "Account No.")
        pin = self._field(f, 1, "Current PIN", show="*")
        ttk.Separator(f).grid(row=2, column=0, columnspan=2, sticky="ew", pady=8)
        ttk.Label(f, text="Leave a field empty if there is no change.\n(Account number and balance cannot be changed.)",
                  foreground="#666").grid(row=3, column=0, columnspan=2, sticky="w")
        name = self._field(f, 4, "New name")
        new_pin = self._field(f, 5, "New PIN", show="*")
        age = self._field(f, 6, "Age")
        email = self._field(f, 7, "New email")
        contact = self._field(f, 8, "New contact")

        def submit():
            ok, msg = Bank.update_details(acc.get(), pin.get(), name.get().strip(), new_pin.get().strip(),
                                          age.get().strip(), email.get().strip(), contact.get().strip())
            self._report(ok, msg)
            if ok:
                self._clear(pin, name, new_pin, age, email, contact)

        ttk.Button(f, text="Update Details", command=submit).grid(row=9, column=0, columnspan=2, pady=16)

    def build_delete(self, f):
        acc = self._field(f, 0, "Account No.")
        pin = self._field(f, 1, "PIN", show="*")

        def submit():
            if not Bank.find_user(acc.get(), pin.get()):
                messagebox.showerror("Error", "No such user exists.")
                return
            if messagebox.askyesno("Confirm", "Do you really want to delete your account?"):
                ok, msg = Bank.delete(acc.get(), pin.get())
                self._report(ok, msg)
                if ok:
                    self._clear(acc, pin)
            else:
                messagebox.showinfo("Cancelled", "Account was not deleted.")

        ttk.Button(f, text="Delete Account", command=submit).grid(row=2, column=0, columnspan=2, pady=20)


if __name__ == "__main__":
    Bank.load()
    BankApp().mainloop()