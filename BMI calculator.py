def Bmi_inteface():
    print("choose an option")
    print("1: check if your under weight")
    print("2: check if you have a normal weight")
    print("3: check if your over weight")
    print("4: check your Body Mass Index")
    print("5: EXIT")

def bmi_handler(choice):
    if choice == "1":
        weight = float(input("enter your weight(in kg): "))
        height = float(input("enter your height(in m): "))
        BMI = weight / (height ** 2)
        if BMI < 18.5:
            print("CATEGORY : UNDER WEIGHT ")
        else:
            print("Body Mass Index does not match this category please try aging")
            return True
    elif choice == "2":
        weight = float(input("enter your weight(in kg): "))
        height = float(input("enter your height(in m): "))
        BMI = weight / (height ** 2)
        if 18.5 <= BMI < 25:
            print("CATEGORY : NORMAL ")
        else:
            print("Body Mass Index does not match this category please try aging")
            return True
    elif choice == "3":
        weight = float(input("enter your weight(in kg): "))
        height = float(input("enter your height(in m): "))
        BMI = weight / (height ** 2)
        if 18.5 <= BMI < 25:
            print("CATEGORY : OVER WEIGHT ")
        else:
            print("Body Mass Index does not match this category please try aging")
            return True
    elif choice == "4":
        weight = float(input("enter your weight(in kg): "))
        height = float(input("enter your height(in m): "))
        BMI = weight / (height ** 2)
        print(f"Your body mass index is: {round(BMI,2)}")
    elif choice == "5":
        print("closed")
        return False
    else:
        print("INVALID CHOICE. TRY AGAING")
        return True
running = True
while running:
    Bmi_inteface()
    user_input = input("Enter a digit: ")
    running = bmi_handler(user_input)