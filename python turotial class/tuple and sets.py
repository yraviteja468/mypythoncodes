numbers=(28,13,221,85,75)
numbers1=(25,56,89)
print(numbers)
print("slice on 2nd amd 3rd",numbers[1:3])
print("Concatenate the tuple ",numbers+numbers1)

favorite_fruits={"Apple","Mango","Grape"}
friendfavorite_fruits={"Banana","watermelon","Mango"}
print("union",favorite_fruits | friendfavorite_fruits)
print("intersection",favorite_fruits & friendfavorite_fruits)
print("difference",favorite_fruits - friendfavorite_fruits)
favorite_fruits.add("watermelon")
print(favorite_fruits)
favorite_fruits.remove("watermelon")
print(favorite_fruits)

my_list=[1,25,88,99]
my_tuple=tuple(my_list)
my_set=set(my_list)
print("Tuples:",my_tuple)
print("Set:",my_set)

my_set.add(4)
print(my_set)



