def calculator():
    print("========= Python Calculator =========")
    print("""
Available Operations:
+   Addition
-   Subtraction
*   Multiplication
/   Division
%   Modulo
//  Floor Division

Type 'exit' to close the calculator.
""")

    while True:
        success = False

        try:
            operation = input("Choose your operation: ").strip()

            if operation.lower() == "exit":
                break

            if operation not in ('+', '-', '*', '/', '%', '//'):
                print("Please choose a correct operation (+, -, *, /, %, //).")
                continue

            n1 = float(input("Choose your first number: "))
            n2 = float(input("Choose your second number: "))

            if operation == '+':
                result = n1 + n2

            elif operation == '-':
                result = n1 - n2

            elif operation == '*':
                result = n1 * n2

            elif operation == '/':
                result = n1 / n2

            elif operation == '%':
                result = n1 % n2

            elif operation == '//':
                result = n1 // n2

            print("Result:", result)
            success = True

        except ValueError:
            print("Please enter valid numbers.")

        except ZeroDivisionError:
            print("Cannot divide by zero.")

        finally:
            if success:
                print("The calculation is done.")

    print("Calculator shutdown.")


calculator()