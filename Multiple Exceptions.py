try:
    num1, num2 = eval(input("Enter two numbers, seprated by a coma : "))
    result = num1 / num2
    print ("Result is", result)

except ZeroDivisionError:
    print ("Divison by zero is error !!")

except SyntaxError:
    print ("Coma is misssing. Enter numbers seperated by coma like this 1, 2")

except:
    print ("Wrong Input")

else:
    print ("NO Exceptions")

finally:
    print ("This will execute no matter what")