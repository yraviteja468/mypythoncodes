'''for i in range(1,11):
    for j in range(1,11):
        print(f"{i}*{j}={i*j}")
    print()


#function with No arguments  but with a return value
def get_number():
    return 42
print(get_number())


#function with arguments  but with a return value

def add(a,b):
    return a+b
print(add(8,5))

#example
def compute_area(l,b):
    area=l*b
    print(area)
compute_area(2,8)

l=int(input("enter a number"))
b=int(input("enter a number"))
a=l*b
print(a)'''
  
#Lambda Function
add=lambda x:x*2
print(add(5))
