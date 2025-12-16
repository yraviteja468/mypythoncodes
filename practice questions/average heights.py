heights=input("enter a random heights:")
heights_list=heights.split()
count=0
for heights in heights_list:
    count=count+1
print(count)
for i in range(count):
    heights_list[i]=int(heights_list[i])
total=0
for person in heights_list:
    total+=person
avg=total/count
print(round(avg))