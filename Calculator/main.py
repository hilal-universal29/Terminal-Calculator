print("""
1. +
2. -
3. x
4. /
5. Exit
""")

while True:
    choice = input("please choose your option: ")

    if choice == "5":
        print("Good Bye 👋")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid Option!")
        continue

    try:
        first = float(input("enter the first number: "))
        second = float(input("enter the second number: "))
    except ValueError:
        print("input must be numbers!")
        continue

    if choice == "1":
        print("the result is:", first + second)

    elif choice == "2":
        print("the result is:", first - second)

    elif choice == "3":
        print("the result is:", first * second)

    elif choice == "4":
        if second == 0:
            print("cannot be divided by 0!")
        else:
            print("the result is:", first / second)
