def celsious_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
def fahrenheit_to_celsious(fahrenheit):
    return (fahrenheit - 32)* 5/9
if __name__=="__main__":
    print(("temperation conversion program"))
    c=float(input("Enter temperature in celsius:"))
    f=celsious_to_fahrenheit(c)
    print(f"{c}={f}")