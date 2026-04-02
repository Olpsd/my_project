print("=" * 30)
print("   ПРОСТОЙ КАЛЬКУЛЯТОР")
print("=" * 30)

print("\nВыберите операцию:")
print("1. Сложение (+)")
print("2. Вычитание (-)")
print("3. Умножение (*)")
print("4. Деление (/)")

choice = input("\nВведите номер операции (1-4): ")

a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))

if choice == '1':
    print(f"\nРезультат: {a} + {b} = {a + b}")
elif choice == '2':
    print(f"\nРезультат: {a} - {b} = {a - b}")
elif choice == '3':
    print(f"\nРезультат: {a} * {b} = {a * b}")
elif choice == '4':
    if b != 0:
        print(f"\nРезультат: {a} / {b} = {a / b}")
    else:
        print("\nОшибка: Деление на ноль!")
else:
    print("\nНеверный выбор операции!")

input("\nНажми Enter для выхода...")