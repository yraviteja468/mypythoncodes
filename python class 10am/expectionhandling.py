'''try:
    width=10
    length/width
except ZeroDivisionError as e:
    print(f"Error:{e}")
except NameError:
    print("variable has been used before defining it")
finally:
    print("Execution completed")

try:
    num=int(input("enter the number:"))
    try:
        result=10/num
    except ZeroDivisionError:
        print("inner block:Division by zero not allowed,")
except ValueError:
    print("Outer block:Invalid input,please enter a number,")
else:
    print(f"Result={result}")
finally:
    print("program is completed")'''
try:
    x=int(input("enter the number:"))
    y=int(input("enter the another number:"))
    print("Result:",x/y)
except(ValueError,ZeroDivisionError):
    print(f"AN error occurred:{e}")
finally:
    print("Execution complete.")



