import re
import hashlib

def is_strong_password(password):
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    if not re.search(r"[!@#$%^&*()_+=\-{}[\]:;\"'<>,.?/]", password):
        return False
    return True

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

print("Create a password")
while True:
    pwd = input("Enter strong password: ")
    if is_strong_password(pwd):
        stored_password = hash_password(pwd)
        print("Password set successfully\n")
        break
    else:
        print("Weak password. Use 8+ chars with upper, lower, number, special char.\n")

print("Login")
for _ in range(3):
    login_pwd = input("Enter password: ")
    if hash_password(login_pwd) == stored_password:
        print("Access Granted")
        break
    else:
        print("Wrong password")
else:
    print("Account locked. Too many attempts.")
