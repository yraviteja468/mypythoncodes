'''s=input("enter a string:")
if s==s[::-1]:
    print("palindrome")
else:
    print("not palindrome")

s="hello world"
vowels="aeiou"
count=sum(1 for ch in s if ch.lower() in vowels)
print("Vowels count:",count)

def factorial(n):
    return 1 if n==0 else n*factorial(n-1)
print(factorial(5))'''

n=1
if n%2==0:
    print("even number")
else:
    print("odd number")

