num1 = float(input("Enter number : "))
operation = input("Enter : (+,-,*,/)")
num2 = float(input("Enter number : "))
if operation == "+" :
    print("result :",num1 + num2 )
elif operation == "-" :
    print("result :",num1 - num2)
elif operation == "*" :
    print ("result :",num1 * num2)
elif operation == "/" :
 if num2  != 0 :
    print(" result :",num1 / num2 )
 else:
    print("error: can't divide by zero !")
else :
    print("invalid operation ! try again") 