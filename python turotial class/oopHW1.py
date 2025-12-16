class moblie:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display_info(self):
        print(f"car brand:{self.brand},price:{self.price}")
my_moble=moblie("Google Pixel",20000)
my_moble.display_info()
my_moble=moblie("IPhone",100000)
my_moble.display_info()


class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display_info(self):
        print(f"student name:{self.name},marks:{self.marks}")
my_student1=student("Ravi",95)
my_student2=student("Teja",55)
my_student3=student("Anu",96)
my_student1.display_info()
my_student2.display_info()
my_student3 .display_info()