history = []

def add():
    result = x + y
    result = str(result)    
    history.append(f"{x} {operation} {y} = {result}")
    print(f"{result}")
    print(history)
def subtract():
    result = x - y
    result = str(result)    
    history.append(f"{x} {operation} {y} = {result}")
    print(f"{result}")
    print(history)
def multiply():
    result = x * y
    result = str(result)   
    history.append(f"{x} {operation} {y} = {result}")
    print(f"{result}")
    print(history)
def divide():
    if y == 0: 
        print("Can't divide by 0!")
    else:
        result = x / y 
        result = str(result)    
        history.append(f"{x} {operation} {y} = {result}")
        print(f"{result}")
        print(history)
def power():
    result = x ** y
    result = str(result)   
    history.append(f"{x} {operation} {y} = {result}")
    print(f"{result}")
    print(history)
def modulus():
    result = x % y
    result = str(result)   
    history.append(f"{x} {operation} {y} = {result}")
    print(f"{result}")
    print(history)

operation_input = False
operation_loop = True

while operation_loop == True: 
    while operation_input == False:
        x = input("Choose a number: ")
        try:
            x = float(x)
        except:
            print("Only numbers!")
            continue
        y = input("Choose another number: ")
        try:
            y = float(y)      
        except:
            print("Only numbers!")
            continue
        operation_input = True

    print("Enter +, -, *, /, ** or % to do an operation:")
    operation = input(" ")


    if operation == "+":
        add()
        operation_input = False      
    elif operation == "-":
        subtract()
        operation_input = False      
    elif operation == "*":
        multiply()
        operation_input = False      
    elif operation == "/":
        divide()
        operation_input = False      
    elif operation == "**":
        power()
        operation_input = False      
    elif operation == "%":
        modulus()
        operation_input = False           
    else:
        print("Invalid!")
 

# When you are done, try to add:

# improved terminal interface
# accept expressions like 2 + 3 * 4 (more advanced)