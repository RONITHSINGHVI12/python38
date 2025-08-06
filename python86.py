length = int(input("Enter the desired password length (8-12): "))
if length < 8 or length > 12:
    print("Error: Password length must be between 8 and 12.")
else:
    print(length)