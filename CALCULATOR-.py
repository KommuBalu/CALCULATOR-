# calculator coding by pawan
def add(n1,n2):
    return n1 + n2


def subtract(n1,n2):
    return n1 - n2

def multiply(n1,n2):
    return n1 * n2

def divide(n1,n2):
    return  n1 / n2

operations={

    "+":add,
    "-":subtract,
    "*":multiply,
    "/":divide

}
def calculator():
    game_continue=True

    num1=float(input("What is your first number: ?"))
    while game_continue:

        for i in operations:
            print(i)
        operation_symbol=input("Pick an operation:  ")
        num2=float(input("What is the next number: "))
        answer=operations[operation_symbol](num1,num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")

        choice =input(f"Type 'y' to continue calculating with {answer} or 'n' to start a new caculation : ")

        if choice == "y":
            num1=answer
        if choice == "n":
            game_continue=False
            print("\n"*6)
            calculator()
calculator()