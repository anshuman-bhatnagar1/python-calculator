def calculator():

    while True:
        
        ope = input("operation choose karo, (+, -, *, /) ya exit likho: ")

        if ope == 'exit':
            break
        try:
            a = float(input("enter the 1st number: "))
            b = float(input("enter the 2nd number: "))
        except:
            print("number hi daalo example 123")
            continue

        if ope == '+':
            print(a + b)
        elif ope == '-':
            print(a - b)
        elif ope == '*':
            print(a * b)
        elif ope == '/':
            if b != 0:
                print(a / b)
            else:
                print("not divide by 0")
        else:
            print("your operation is wrong plese choose correct operation: ")
calculator()
