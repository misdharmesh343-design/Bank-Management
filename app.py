import json
import os
import random
import string

import streamlit as st

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
MAX_DEPOSIT = 10000


# ---------------------------------------------------------------------------
# Backend (same data.json format as your original code)
# ---------------------------------------------------------------------------
class Bank:
    data = []

    @classmethod
    def load(cls):
        # Streamlit re-runs the script on every click, so always reload from disk
        try:
            with open(DB_FILE, "r") as fs:
                cls.data = json.loads(fs.read())
        except FileNotFoundError:
            cls.data = []
        except Exception as err:
            st.error(f"Could not read data file: {err}")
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
        for u in cls.data:
            if u["accountNo."] == account_no.strip() and str(u["pin"]).zfill(4) == pin.strip().zfill(4):
                return u
        return None

    # Each action returns (success, result_or_message)
    @classmethod
    def create_account(cls, name, age, contact, email, pin):
        if not name.strip():
            return False, "Name cannot be empty."
        if age < 18:
            return False, "You must be 18 or older to open an account."
        if not contact.strip().isdigit():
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
        if amount <= 0:
            return False, "Enter a positive amount."
        if amount > MAX_DEPOSIT:
            return False, f"Sorry, you can deposit at most {MAX_DEPOSIT} at a time."
        user["balance"] += amount
        cls.save()
        return True, f"Money deposited successfully. New balance: {user['balance']}"

    @classmethod
    def withdraw(cls, acc, pin, amount):
        user = cls.find_user(acc, pin)
        if not user:
            return False, "No such user exists."
        if amount <= 0:
            return False, "Enter a positive amount."
        if user["balance"] < amount:
            return False, "Insufficient funds."
        user["balance"] -= amount
        cls.save()
        return True, f"Money withdrawn successfully. New balance: {user['balance']}"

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
st.set_page_config(page_title="Bank Management System", page_icon="🏦", layout="centered")
Bank.load()

st.title("🏦 Bank Management System")

PAGES = {
    "➕ Create Account": "create",
    "💰 Deposit": "deposit",
    "💸 Withdraw": "withdraw",
    "📄 Show Details": "details",
    "✏️ Update Details": "update",
    "🗑️ Delete Account": "delete",
}
choice = st.sidebar.radio("Menu", list(PAGES.keys()))
st.sidebar.divider()
st.sidebar.metric("Total accounts", len(Bank.data))
page = PAGES[choice]

st.subheader(choice)


def result(ok, msg):
    (st.success if ok else st.error)(msg)


if page == "create":
    with st.form("create_form", clear_on_submit=False):
        name = st.text_input("Name")
        col1, col2 = st.columns(2)
        age = col1.number_input("Age", min_value=0, max_value=120, value=18, step=1)
        contact = col2.text_input("Contact")
        email = st.text_input("Email ID")
        pin = st.text_input("4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Create Account", type="primary")

    if submitted:
        ok, res = Bank.create_account(name, int(age), contact, email, pin)
        if ok:
            st.success("Bank account created successfully!")
            st.warning("Save your account number - you need it for every other action.")
            st.code(res["accountNo."], language=None)
            st.table({k: [str(v)] for k, v in res.items() if k != "pin"})
            st.balloons()
        else:
            st.error(res)

elif page in ("deposit", "withdraw"):
    with st.form(f"{page}_form", clear_on_submit=True):
        acc = st.text_input("Account number")
        pin = st.text_input("4-digit PIN", type="password", max_chars=4)
        amount = st.number_input("Amount", min_value=0, step=100)
        submitted = st.form_submit_button(page.capitalize(), type="primary")

    if submitted:
        action = Bank.deposit if page == "deposit" else Bank.withdraw
        ok, msg = action(acc, pin, int(amount))
        result(ok, msg)

elif page == "details":
    with st.form("details_form"):
        acc = st.text_input("Account number")
        pin = st.text_input("4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Show Details", type="primary")

    if submitted:
        user = Bank.find_user(acc, pin)
        if not user:
            st.error("No such user exists.")
        else:
            st.metric("Balance", user["balance"])
            st.table({k: [str(v)] for k, v in user.items() if k not in ("pin", "balance")})

elif page == "update":
    st.caption("Leave a field empty if there is no change. Account number and balance cannot be changed.")
    with st.form("update_form", clear_on_submit=True):
        acc = st.text_input("Account number")
        pin = st.text_input("Current PIN", type="password", max_chars=4)
        st.divider()
        name = st.text_input("New name")
        new_pin = st.text_input("New PIN", type="password", max_chars=4)
        age = st.text_input("Age")
        email = st.text_input("New email")
        contact = st.text_input("New contact")
        submitted = st.form_submit_button("Update Details", type="primary")

    if submitted:
        ok, msg = Bank.update_details(
            acc, pin, name.strip(), new_pin.strip(), age.strip(), email.strip(), contact.strip()
        )
        result(ok, msg)

elif page == "delete":
    with st.form("delete_form", clear_on_submit=True):
        acc = st.text_input("Account number")
        pin = st.text_input("4-digit PIN", type="password", max_chars=4)
        confirm = st.checkbox("I really want to delete my account")
        submitted = st.form_submit_button("Delete Account", type="primary")

    if submitted:
        if not confirm:
            st.info("Bypassed - tick the confirmation box to delete your account.")
        else:
            ok, msg = Bank.delete(acc, pin)
            result(ok, msg)