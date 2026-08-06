import re

def check_password(password):
    score = 0
    remarks = []

    if len(password) >= 8:
        score += 1
    else:
        remarks.append("Password should be 8+ characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        remarks.append("Add capital letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        remarks.append("Add a number")

    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        remarks.append("Add a special symbol")

    if score == 4:
        return "Strong", remarks
    elif score >= 2:
        return "Medium", remarks
    else:
        return "Weak", remarks

# Test karne ke liye
pwd = input("Enter password: ")
strength, tips = check_password(pwd)
print("Strength:", strength)
print("Tips:", tips)