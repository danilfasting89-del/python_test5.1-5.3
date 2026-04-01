def calculator():
    print("Введіть два числа та операцію (+, -, *, /).")
    while True:
        try:
            num1 = float(input("Перше число: "))
            op = input("Операція (+, -, *, /): ").strip()
            num2 = float(input("Друге число: "))

            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                if num2 == 0:
                    print("Помилка: ділення на нуль!")
                    continue
                result = num1 / num2
            else:
                print("Невідома операція. Спробуйте ще раз.")
                continue

            print(f"Результат: {result}")

        except ValueError:
            print("Помилка: введіть коректні числа.")
            continue

        cont = input("Продовжити? (yes для продовження, будь-що інше для виходу): ").strip().lower()
        if cont not in ('yes'):
            print("Дякую за використання калькулятора!")
            break

if __name__ == "__main__":
    calculator()