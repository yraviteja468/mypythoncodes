my_set={1,2,3,4,5}
print(my_set)

my_set.add(6)
print(my_set)

my_set.remove(2)
print(my_set)
print(3 in my_set)

set1={1,2,3,4}
set2={3,4,5,6}
print(set1 | set2) #union
print(set1 & set2) #intersection
print(set1 - set2) #difference
print(set1 ^ set2) #symmetric difference