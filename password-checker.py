password = input("Enter your password:")
length = len(password)
print("Length : ", length)
if length < 8:
    print("short length")
elif length >= 12:
    print("Excellent length")
else:
    print("good length")

has_upper = False
has_number = False
has_lower = False
has_symbol = False


for char in password :
    if char .isupper():
        has_upper = True
    if char .isdigit():
        has_number = True
    if char .islower():
        has_lower = True
    if not char .isalnum():
        has_symbol = True

common_words = ["password","1234567890","qwerty","lovely","abcdef","welcome"]
is_common = False
for word in common_words:
    if word in password.lower():
        is_common = True

score = 0

if length >= 12:
    score += 2
elif length >= 8:
    score += 1

if has_upper:
    score += 1
if has_lower:
    score += 1
if has_number:
    score += 1
if has_symbol:
    score += 1

if is_common or length < 8 or score <= 3:
    strength = "Weak"
elif score <= 5 or length < 12:
    strength = "Medium"
else:
    strength = "Strong"

    
print("Suggestions:")

if length < 12:
    print("- Use at least 12 characters")
if not has_upper:
    print("- Add a capital letter")
if not has_lower:
    print("- Add a small letter")
if not has_number:
    print("- Add a number")
if not has_symbol:
    print("- Add a symbol")


print("Uppercase:",has_upper)
print("Number:",has_number)
print("lowercase:",has_lower)
print("symbol:",has_symbol)
print("common pattern:",is_common)
print("Strength:", strength)
