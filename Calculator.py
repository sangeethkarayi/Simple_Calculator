while True:
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    print("Select operation: \n 1. Addition \n 2. Subtraction \n 3. Multiplication \n 4. Division")
    choice=input("Enter choice(1/2/3/4): ")
    if choice == '1':
        print("Result:", a + b)
    elif choice == '2':
        print("Result:", a - b)
    elif choice == '3':
        print("Result:", a * b)
    elif choice == '4':
        if b != 0:
            print("Result:", a / b)
        else:
            print("Division by zero is not allowed.")
    else:
        print("Invalid choice.")
    print("Do you want to perform another calculation? (yes/no)")
    val= input().strip().lower()
    if val != 'yes':
        print("Exiting the calculator.")
        break