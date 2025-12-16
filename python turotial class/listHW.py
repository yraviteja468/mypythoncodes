list=[10,20,30,40,70]
list.append(90)
print("adding new one at end",list)
list.insert(1,15)
print("another new one second postion",list)
list.pop(4)
print("remove the third element",list)

list.sort(reverse=True)
print("sorted descending",list)
list.reverse()
print("reverse the items",list)

print(list[:3])
print(list[-2])
print(list[::-1])
print(list[1:6:2])
