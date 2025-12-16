def reversewords(s):
    words=s.split()
    words=words[::-1]
    return " ".join(words)
s=input("enter a sentance:")
result=reversewords(s)
print(result)