import time

def test():
    marks = 0
    print("Lets start your quiz")
    print("*" * 30)

    # -------- FIRST QUESTION --------
    print("YOUR FIRST QUESTION")
    print("Where do we use break statement?")
    print("1. To check the condition")
    print("2. Used in loop statements")
    print("3. To stop the loop")
    print("4. All the above")

    st = time.perf_counter()
    try:
        n = int(input("Enter your option: "))
    except ValueError:
        print("Invalid input")
        n = 0
    ed = time.perf_counter()

    if (ed - st) <= 5:
        match n:
            case 3:
                print("Correct, you are awesome")
                marks += 5
            case _:
                print("Incorrect")
    else:
        print("You are out of time")

    print("*" * 25)

    # -------- SECOND QUESTION --------
    print("YOUR SECOND QUESTION")
    print("What is the correct syntax to output the type of variable?")
    print("1. print(typeof(x))")
    print("2. print(typeOf(x))")
    print("3. print(type(x))")
    print("4. print(typeof x)")

    st1 = time.perf_counter()
    try:
        n1 = int(input("Enter your option: "))
    except ValueError:
        print("Invalid input")
        n1 = 0
    ed1 = time.perf_counter()

    if (ed1 - st1) <= 5:
        match n1:
            case 3:
                print("Correct, you are awesome")
                marks += 5
            case _:
                print("Incorrect")
    else:
        print("You are out of time")

    print("*" * 25)

    # -------- THIRD QUESTION --------
    print("YOUR LAST QUESTION")
    print("What is the correct syntax to print hello world?")
    print("1. print(hello world)")
    print("2. print helloworld")
    print("3. print(x)")
    print("4. print('hello world')")

    st2 = time.perf_counter()
    try:
        n2 = int(input("Enter your option: "))
    except ValueError:
        print("Invalid input")
        n2 = 0
    ed2 = time.perf_counter()

    if (ed2 - st2) <= 5:
        match n2:
            case 4:
                print("Correct, you are awesome")
                marks += 5
            case _:
                print("Incorrect")
    else:
        print("You are out of time")

    print("*" * 25)
    print("Your total marks are:", marks)


# call function
test()
