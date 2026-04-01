import string
import keyword

name = input()

is_valid = True

# 1. Не може починатися з цифри
if name[0].isdigit():
    is_valid = False

# 2. Не може містити великі літери
if any(ch.isupper() for ch in name):
    is_valid = False

# 3. Не може містити пробіли або знаки пунктуації (крім "_")
for ch in name:
    if ch in string.punctuation and ch != "_":
        is_valid = False
    if ch == " ":
        is_valid = False

# 4. Не може бути ключовим словом
if name in keyword.kwlist:
    is_valid = False

# 5. Не може містити "__"
if "__" in name:
    is_valid = False

print(is_valid)