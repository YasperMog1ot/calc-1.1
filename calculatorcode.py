history = []
answer = None


def calculate(a,b,op):
    if op == "+":
        return a+b
    elif op == "-":
        return a-b
    elif op == "*":
        return a*b
    elif op == "/":
        if b != 0:
            return a/b
    elif op == "**":
        return a**b
    elif op == "%":
        return a*b/100



def show_history():
    for x in history:
        print(x)




while True:
    print("1. new calculation")
    print("2. use last answer")
    print("3. show history")
    print("4. clear history")
    print("5. exit")

    choice = input("choose: ")

    if choice == "5":
        break
    elif choice == "3":
        show_history()
    elif choice == "4":
        history.clear()
        print("history cleared")
    elif choice == "1" or choice == "2":
        if choice == "1":
            a = float(input("first number: "))
        else:
            if answer == None:
                print("no last answer")
                continue
            a = answer
            print("first number:", a)

        op = input("choose +, -, *, /, **, %: ")
        b = float(input("second number: "))
        result = calculate(a,b,op)

        if result == None:
            print("error")
        else:
            answer = result
            if op == "%":
                text = str(a) + "% of " + str(b) + " = " + str(answer)
            else:
                text = str(a) + op + str(b) + " = " + str(answer)
            print(text)
            history.append(text)
    else:
        print("wrong choice")