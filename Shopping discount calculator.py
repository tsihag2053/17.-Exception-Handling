
valid = False
while not valid:
    try:
        bill = float(input("Bill amount: "))
        discount = float(input("Discount percent: "))
        people = int(input("Number of people: "))

        discount_amount = bill * discount / 100
        final_bill = bill - discount_amount
        each = final_bill / people

    except ValueError:
        print("Invalid input. Please enter numeric values.")

    except ZeroDivisionError:
        print("Number of people cannot be zero.")

    else:
        print("The final bill is:", final_bill)
        print("Each person should pay:", each)
        valid = True

    finally:
        print("Attempt finished.")
