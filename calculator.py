print("=" * 40)
print("       SIMPLE CALCULATOR")
print("=" * 40)

print("\nSelect operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("\nEnter choice (1-4): ")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == '1':
    print(f"\nResult: {a} + {b} = {a + b}")
elif choice == '2':
    print(f"\nResult: {a} - {b} = {a - b}")
elif choice == '3':
    print(f"\nResult: {a} * {b} = {a * b}")
elif choice == '4':
    if b != 0:
        print(f"\nResult: {a} / {b} = {a / b}")
    else:
        print("\nError: Division by zero!")
else:
    print("\nInvalid choice!")

input("\nPress Enter to exit...")