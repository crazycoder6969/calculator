def calculator():
    print("===== BASIC CALCULATOR =====")
    print("Select an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    
    while True:
        choice = input("\nEnter your choice (1/2/3/4): ")

        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    result = num1 + num2
                    print("Result:", result)

                elif choice == '2':
                    result = num1 - num2
                    print("Result:", result)

                elif choice == '3':
                    result = num1 * num2
                    print("Result:", result)

                elif choice == '4':
                    if num2 == 0:
                        print("Error: Division by zero is not allowed.")
                    else:
                        result = num1 / num2
                        print("Result:", result)

            except ValueError:
                print("Invalid input! Please enter numerical values.")

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

        again = input("\nDo you want to perform another calculation? (yes/no): ")

        if again.lower() != 'yes':
            print("Thank you for using the calculator!")
            break


if __name__ == "__main__":
    calculator()
