class parenr1:
    def method1(self):
        print("parent1 method")
class parenr2:
    def method2(self):
        print("parent2 method")
class child(parenr1,parenr2):
    def child_method(self):
        print("child method")
obj=child()
obj.method1()
obj.method2()
obj.child_method()