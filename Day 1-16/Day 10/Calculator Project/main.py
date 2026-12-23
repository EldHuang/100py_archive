import art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

previous_answer = 0
use_value_again = False

print(art.logo)

while True:

    if not use_value_again:
        num1 = float(input("First Number >>> "))
        operation = str(input("+\n-\n*\n/\nChoose Operation >>> "))
        num2 = float(input("Second Number >>> "))

        print(operations[operation](num1, num2))
        previous_answer = operations[operation](num1, num2)

    if use_value_again:
        operation = str(input("+\n-\n*\n/\nChoose Operation >>> "))
        num2 = float(input("Second Number >>> "))

        print(operations[operation](previous_answer, num2))
        previous_answer = operations[operation](previous_answer, num2)


    same_input = input("Use Answer as Input? Y/N >>> ").lower()

    if same_input == "y":
        use_value_again = True
    else:
        use_value_again = False
