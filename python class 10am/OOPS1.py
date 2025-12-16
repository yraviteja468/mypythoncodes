class calculator:
    num=100
    def getdata(self):
        print("i am now execting as method in class")
obj=calculator()
print(obj.num)
obj.getdata()

class car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def display_info(self):
        print(f"car Brand:{self.brand},Model:{self.model}")
my_car=car("BMW","C1")
my_car.display_info()

class fruits:
    def __init__(self,type,amount):
        self.type=type
        self.amount=amount
    def show_info(self):
        print(f"fruits type:{self.type},amount:₹{self.amount}")
my_fruit1=fruits("Banana","30")
my_fruit2=fruits("apple","100")
my_fruit1.show_info()
my_fruit2.show_info()