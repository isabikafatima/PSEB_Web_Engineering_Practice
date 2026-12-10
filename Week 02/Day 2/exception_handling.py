# Try-except example
try:
    number = int(input("Enter a number: "))
    print("Your number is:", number)
except ValueError:
    print("Please enter a valid whole number.")
