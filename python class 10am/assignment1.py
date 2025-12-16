aTuple = (100, 200, 300, 400, 500)
print(aTuple[-2])
print(aTuple[-4:-1])




aTuple = (10, 20, 30, 40, 50, 60, 70, 80)
print(aTuple[2:5], aTuple[:4], aTuple[3:])

aTuple = (100,)
print(aTuple * 2)

aTuple = ("Orange")
print(type(aTuple))


aTuple = "Yellow", 20, "Red"
a, b, c = aTuple
print(a)






dict1 = {"key1":1, "key2":2}
dict2 = {"key2":2, "key1":1}
print(dict1 == dict2)


num=int(input("enter a number"))
if num%2==0:
    print("even")
else:
    print("odd")