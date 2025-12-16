for i in range(1,31):
    if i%3==0:
        print(i)

sum=0
for i in range(1,11):
    sum+=i
print("sum of first 10 numbers",sum)

name=input("enter a name")
for i in name:
    print(i)


word=input("enter a word")
vowels= "aeiouAEIOU"
count=0
for i in  range (len(word)):
    if word[i] in vowels:
        count+=i
print("number od vowels:",count)
