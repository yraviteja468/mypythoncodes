#Check if a Number is Positive and Negative in Python
'''num=int(input("enter anumber:"))
if num>0:
    print("positive number")
elif num<0:
    print("negative number")
else:
    print("zero")

#Even or Odd number:

num=int(input("enter a number:"))
if num%2==0:
    print("Even number")
else:
    print("Odd number")

#Find the Sum of The First N Natural Numbers in Python
num=int(input("enter a number:"))
sum=0
for i in range(num+1):
    sum+=i
print(sum)

 #Sum of N natural numbers:
num,sum=int(input("enter a number:")),0
for i in range(num+1):
    sum+=i
print(sum)'''

#Find the Sum of the Numbers in a Given Range
num1=int(input("enter a first number:"))
num2=int(input("enter a second number:"))
sum=0
for i in range(num1,num2+1):
    sum+=i
print(sum)