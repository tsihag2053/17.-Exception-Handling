try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2
    print("The result is: ", result)
except ZeroDivisionError as ex:
    print("Division by zero is not allowed.")
except ValueError as ex:
    print("Please enter whole valid numbers.")
except:
    print("WRONG INPUT!")
else:
    print("No exceptions")
finally:
    print("This will execute no matter what.")