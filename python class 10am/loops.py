fruits=["apple","mango","orange","kiwi"]
for demo in fruits:
    print(demo)

for i in range(1,10): #n-1
    print(i)


temp=77
while temp>=68 and temp<=77:
    print("room temp is maintained at {} deg".format(temp))
    temp=temp-1

number=1
for i in range(1,5):
    for j in range(1,5):
        print(number,end=" ")
        number=number+1
    print()

for i in range(1,11):
    if i==5:
        continue
    else:
        print(i)
i=1
while i<=4:
    print("*"*i)
    i+=1