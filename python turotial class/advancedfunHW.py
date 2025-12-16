add=lambda x,y:x*y
print(add(6,7))

def total_sum(*numbers):
    result=0
    for num in numbers:
        result+=num
    return result
print(total_sum(1,5,8,9))

def student(**detalis):
    for key,value in detalis.items():
        print(f"{key}:{value}")
student(name="ravi",age=22,gender="male")

