import random
import string

def check_strength(password):
    length = len(password)
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_spec = any(char in string.punctuation for char in password)
    
    score = sum([length >= 12, has_upper, has_lower, has_digit, has_spec])
    
    if score == 5:
        return "Strong 💪"
    elif score >= 3:
        return "Moderate ⚠️"
    else:
        return "Weak ❌"

def generate_secure_password(length=14):
    if length < 8:
        print("Password should be at least 8 characters long.")
        return None
        
    all_characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(all_characters) for _ in range(length))
    return password

if __name__ == "__main__":
    print("--- Secure Password Tool ---")
    generated = generate_secure_password(16)
    print(f"Generated Password: {generated}")
    print(f"Password Strength : {check_strength(generated)}")
