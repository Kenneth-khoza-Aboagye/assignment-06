def math_menu():
    print("choose an option")
    print("1: multiply")
    print("2: even number")
    print("3: odd number")
    print("4: prime number")
    print("5: EXIT")

def menu_handler(choice):
    if choice == "1":
        num1 = int(input("Enter a number: "))
        num2 = int(input("Enter a second number: "))
        sum = num1 * num2 
        print(f"multiplied number is {sum}")
        for i in range(0,sum,num2):
            print(i)
    elif choice == "2":
        number = int(input("enter a number: "))
        if number %2 == 0:
            print("number is even")
        elif number %2 != 0:
            print("number is not an even number")
    elif choice == "3":
        number = int(input("enter a number: "))
        if number %2 == 0:
            print("number is not an odd number")
        elif number %2 != 0:
            print("number is an odd number")
    elif choice == "4":
        endder = int(input("Enter a number to end: "))
        for num in range(2,endder + 1):
            for i in range (2,num):
                if num % i == 0:
                    break
            else:
                print(num)
    elif choice == "5":
        print("closed")
        return False
    else:
        print("INVALID CHOICE. TRY AGAING")
        return True
running = True
while running:
    math_menu()
    user_input = input("Enter a digit: ")
    running = menu_handler(user_input)