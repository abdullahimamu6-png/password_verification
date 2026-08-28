special_char = "@#$%!&*"
common_passwords = [
    "123456", "password", "222333",
    "admin", "admin123", "12345678"
]

def is_digit(password):
    return any(char.isdigit() for char in password)

def is_upper(password):
    return any(char.isupper() for char in password)

def is_lower(password):
    return any(char.islower() for char in password)

def has_special(password):
    return any(char in special_char for char in password)

# ---- Registration ----
print("=== REGISTER ===")
while True:
    password = input("Enter a password: ")
    problems = []
    score = 0

    # Common password check
    if password.lower() in common_passwords:
        print("❌ Password is too common. Try again.")
        continue

    # Strength scoring
    if len(password) >= 8:
        score += 1
    else:
        problems.append("Less than 8 characters")

    if is_digit(password):
        score += 1
    else:
        problems.append("Missing digit")

    if is_upper(password):
        score += 1
    else:
        problems.append("Missing uppercase letter")

    if is_lower(password):
        score += 1
    else:
        problems.append("Missing lowercase letter")

    if has_special(password):
        score += 1
    else:
        problems.append("Missing special character")

    # Result
    print(f"Password strength score: {score}/5")
    if problems:
        print("Weak password ❌")
        for p in problems:
            print("-", p)
    else:
        print("Strong password 💪🔐")
        print("Password set successfully!\n")
        break  # registration successful

# ---- Login ----
MAX_LOGIN_ATTEMPTS = 3
print("=== LOGIN ===")
for attempt in range(1, MAX_LOGIN_ATTEMPTS + 1):
    login_pass = input(f"Attempt {attempt}/{MAX_LOGIN_ATTEMPTS} - Enter your password: ")
    if login_pass == password:
        print("✅ Login successful! Welcome!")
        break
    else:
        print("❌ Incorrect password.")
else:
    print("🚫 Maximum login attempts reached. Access blocked.")