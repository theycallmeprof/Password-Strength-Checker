import tkinter as tk
from tkinter import ttk

MIN_LENGTH = 8

# ==================================================
# PASSWORD ANALYSIS & RECOMMENDATIONS
# ==================================================
def check_password_strength(password):
    checks = {
        "length": len(password) >= MIN_LENGTH,
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "digit": any(c.isdigit() for c in password),
        "symbol": any(not c.isalnum() and not c.isspace() for c in password)
    }
    
    if not checks["length"]:
        return "Weak", 0, checks

    score = sum(checks.values())
    strength = "Weak" if score <= 2 else "Medium" if score <= 4 else "Strong"
    return strength, score, checks

def generate_recommendations(checks):
    recs = []
    if not checks["length"]: recs.append(f"Use at least {MIN_LENGTH} characters.")
    if not checks["uppercase"]: recs.append("Add at least one uppercase letter.")
    if not checks["lowercase"]: recs.append("Add at least one lowercase letter.")
    if not checks["digit"]: recs.append("Add at least one number.")
    if not checks["symbol"]: recs.append("Add at least one special symbol.")
    return recs

def validate_password_input(proposed_value):
    return not any(char.isspace() for char in proposed_value)

# ==================================================
# GUI LOGIC FUNCTIONS
# ==================================================
def test_password():
    password = password_entry.get()

    if not password:
        update_gui_error("Please enter a password", "Password field cannot be empty.")
        return

    if any(char.isspace() for char in password):
        update_gui_error("Whitespace is not allowed", "Remove all spaces or whitespace characters from the password.")
        return

    strength, score, checks = check_password_strength(password)
    
    # Update Strength, Score and Progress Bar
    str_colors = {"Weak": "#dc2626", "Medium": "#d97706", "Strong": "#15803d"}
    strength_label.config(text=f"Password Strength: {strength}", fg=str_colors[strength])
    score_label.config(text=f"Security Score: {score}/5")
    progress_bar["value"] = score * 20

    # Update Security Checks Labels
    check_labels = {
        "length": (length_result, f"Minimum {MIN_LENGTH} characters"),
        "uppercase": (uppercase_result, "Contains uppercase letter"),
        "lowercase": (lowercase_result, "Contains lowercase letter"),
        "digit": (digit_result, "Contains number"),
        "symbol": (symbol_result, "Contains special symbol")
    }
    for key, (lbl, msg) in check_labels.items():
        lbl.config(text=f"{'✓' if checks[key] else '✗'}  {msg}", fg="#15803d" if checks[key] else "#dc2626")

    # Update Recommendations
    recs = generate_recommendations(checks)
    if recs:
        recommendation_label.config(text="Recommendations:\n• " + "\n• ".join(recs), fg="#b91c1c")
    else:
        recommendation_label.config(text="All security requirements passed.", fg="#15803d")

def update_gui_error(title_msg, rec_msg):
    strength_label.config(text=title_msg, fg="#dc2626")
    score_label.config(text="Security Score: 0/5")
    progress_bar["value"] = 0
    clear_check_results()
    recommendation_label.config(text=rec_msg, fg="#dc2626")

def clear_check_results():
    labels = [
        (length_result, f"Minimum {MIN_LENGTH} characters"),
        (uppercase_result, "Contains uppercase letter"),
        (lowercase_result, "Contains lowercase letter"),
        (digit_result, "Contains number"),
        (symbol_result, "Contains special symbol")
    ]
    for lbl, msg in labels:
        lbl.config(text=f"○  {msg}", fg="#555555")

def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show")

def clear_fields():
    password_entry.delete(0, tk.END)
    password_entry.config(show="*")
    show_button.config(text="Show")
    strength_label.config(text="Password Strength: Not Tested", fg="#333333")
    score_label.config(text="Security Score: 0/5")
    progress_bar["value"] = 0
    clear_check_results()
    recommendation_label.config(text="")
    password_entry.focus()

# ==================================================
# MAIN WINDOW & STYLES
# ==================================================
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("650x720")
root.resizable(False, False)
root.configure(bg="#f4f6f8")

validate_password_command = (root.register(validate_password_input), "%P")

style = ttk.Style()
style.theme_use("default")
style.configure("Custom.Horizontal.TProgressbar", thickness=18)

# ==================================================
# WIDGETS LAYOUT
# ==================================================
main_frame = tk.Frame(root, bg="white", bd=1, relief="solid")
main_frame.pack(padx=30, pady=30, fill="both", expand=True)

title_label = tk.Label(main_frame, text="PASSWORD STRENGTH CHECKER", font=("Arial", 20, "bold"), bg="white", fg="#1f2937")
title_label.pack(pady=(25, 5))

subtitle_label = tk.Label(main_frame, text="Analyze password security using rule-based validation", font=("Arial", 10), bg="white", fg="#6b7280")
subtitle_label.pack(pady=(0, 20))

input_frame = tk.Frame(main_frame, bg="white")
input_frame.pack(pady=10)

password_label = tk.Label(input_frame, text="Enter Password:", font=("Arial", 11, "bold"), bg="white", fg="#374151")
password_label.grid(row=0, column=0, padx=5, pady=5)

password_entry = tk.Entry(input_frame, width=28, font=("Arial", 12), show="*", bd=1, relief="solid", validate="key", validatecommand=validate_password_command)
password_entry.grid(row=0, column=1, padx=5, pady=5, ipady=5)

show_button = tk.Button(input_frame, text="Show", width=8, command=toggle_password, cursor="hand2")
show_button.grid(row=0, column=2, padx=5)

test_button = tk.Button(main_frame, text="Test Password", font=("Arial", 11, "bold"), width=22, bg="#2563eb", fg="white", activebackground="#1d4ed8", activeforeground="white", relief="flat", cursor="hand2", command=test_password)
test_button.pack(pady=15, ipady=6)

strength_label = tk.Label(main_frame, text="Password Strength: Not Tested", font=("Arial", 14, "bold"), bg="white", fg="#333333")
strength_label.pack(pady=(10, 5))

score_label = tk.Label(main_frame, text="Security Score: 0/5", font=("Arial", 10), bg="white", fg="#6b7280")
score_label.pack(pady=5)

progress_bar = ttk.Progressbar(main_frame, orient="horizontal", length=450, mode="determinate", maximum=100, style="Custom.Horizontal.TProgressbar")
progress_bar.pack(pady=12)

# Security Checks Panel
checks_frame = tk.LabelFrame(main_frame, text=" Security Checks ", font=("Arial", 11, "bold"), bg="white", fg="#374151", padx=20, pady=15)
checks_frame.pack(padx=40, pady=15, fill="x")

length_result = tk.Label(checks_frame, text=f"○  Minimum {MIN_LENGTH} characters", font=("Arial", 10), bg="white", fg="#555555", anchor="w")
length_result.pack(fill="x", pady=3)

uppercase_result = tk.Label(checks_frame, text="○  Contains uppercase letter", font=("Arial", 10), bg="white", fg="#555555", anchor="w")
uppercase_result.pack(fill="x", pady=3)

lowercase_result = tk.Label(checks_frame, text="○  Contains lowercase letter", font=("Arial", 10), bg="white", fg="#555555", anchor="w")
lowercase_result.pack(fill="x", pady=3)

digit_result = tk.Label(checks_frame, text="○  Contains number", font=("Arial", 10), bg="white", fg="#555555", anchor="w")
digit_result.pack(fill="x", pady=3)

symbol_result = tk.Label(checks_frame, text="○  Contains special symbol", font=("Arial", 10), bg="white", fg="#555555", anchor="w")
symbol_result.pack(fill="x", pady=3)

recommendation_label = tk.Label(main_frame, text="", font=("Arial", 10), bg="white", fg="#b91c1c", justify="left", anchor="w", wraplength=480)
recommendation_label.pack(padx=50, pady=10, fill="x")

clear_button = tk.Button(main_frame, text="Clear", font=("Arial", 10), width=15, bg="#e5e7eb", fg="#1f2937", relief="flat", cursor="hand2", command=clear_fields)
clear_button.pack(pady=15, ipady=4)

# Events
password_entry.focus()
root.bind("<Return>", lambda event: test_password())

root.mainloop()