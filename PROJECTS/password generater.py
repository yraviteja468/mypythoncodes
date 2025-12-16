import random
letters_lower = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols_basic = [
    '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
    '-', '_', '=', '+',
    '{', '}', '[', ']', '|', '\\',
    ':', ';', '"', "'", '<', '>', ',', '.', '?', '/'
]
print("Welcome to Password Generator!")
n_letters=int(input("how many letters you want to your password:"))
n_symblos=int(input("how many symbols you want to your password:"))
n_numbers=int(input("how many numbers you want to your password:"))
password=""
for i in range(1,n_letters+1):
    char=random.choice(letters_lower)
    password+=char
for i in range(1,n_symblos+1):
    char=random.choice(symbols_basic)
    password+=char
for i in range(1,n_numbers+1):
    char=random.choice(numbers)
    password+=char
print(password)