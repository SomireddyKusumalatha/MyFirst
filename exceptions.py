
try:
    a = int(input("Enter a number"))
    b = 10/a
except ZeroDivisionError:
    print("Error occured due to division by zero. Division by zero not allowed")
except Exception as e:
    print("Error is" + str(e))
else:
    print("No errors.... good going!")
finally:
    print("The end")
