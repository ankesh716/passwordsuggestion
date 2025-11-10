import random
import string

print("=== Strong Password Suggestion Program ===")

# Ask user for desired password length
length = int(input("Enter password length: "))

# Create a list of all possible characters
all_characters = string.ascii_letters + string.digits + string.punctuation
# ascii_letters = a-z + A-Z
# digits = 0-9
# punctuation = symbols like !@#$%^&*

# Generate random password using given length
password = ""
for i in range(length):
    password += random.choice(all_characters)

# Show suggested password
print("\nSuggested Password:", password)

# Check password strength
strength = 0

if len(password) >= 12:
    strength += 1
if any(c.islower() for c in password):
    strength += 1
if any(c.isupper() for c in password):
    strength += 1
if any(c.isdigit() for c in password):
    strength += 1
if any(c in string.punctuation for c in password):
    strength += 1

# Display password strength
if strength == 5:
    print("Password Strength: 💪 Very Strong")
elif strength >= 3:
    print("Password Strength: 🙂 Strong")
else:
    print("Password Strength: ⚠️ Weak")
