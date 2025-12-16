def greet(*agrs):
    for name in agrs :
        print("Hello",name,"how are you")
greet("Ravi","teja","David","Rutu")
def add_num(*agrs):
    total=(agrs)
    print("sum",total)
add_num(1,2,3)
add_num(12,3,45,89,76,10,89)

def greet(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} say {value}")
greet(jonh="hello",ravi="hi",teja="bye")


def demo(*agrs,**kwargs):
    print("positional arguments:")
    for arg in agrs:
        print(arg)
    print("\nkeyword arguments:")
    for key,value in kwargs.items():
        print(f"{key} say {value}")
demo(1,2,3,name="Ravi",age=23)
