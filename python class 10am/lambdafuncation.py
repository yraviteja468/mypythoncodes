'''add=lambda x,y:x+y
print(add(9,9))

z=lambda a,b,c:a+b*c
print(z(2,4,6))

def myfunc(n):
    return lambda a,b:a*b*n
mytri=myfunc(3)
print(mytri(10,2))

print("enter your name:")
myname=input()
print("Nice to meet you"+myname)
print("length of your name:")
print(len(myname))
print("enter your age:")
myage=input()
print("you will be"+str((int(myage))+1) + "in a next year")'''

#Recursive function
def fact(n):
    if n==1:
        return n
    else:
        return n*fact(n-1)
print(fact(6))

def countdown(n):
    if n<=0:
        print("Lets Go!")
    else:
        print(n)
        countdown(n-1)
countdown(10)

def square(x):
    return x*x
numbers=[1,2,3,4,5]
squared_numbers=map(square,numbers)
print(list(squared_numbers))
