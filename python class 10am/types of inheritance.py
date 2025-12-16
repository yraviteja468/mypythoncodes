#1.Single Inheritance
'''class parent:
    def show(self):
        print("This is parent class")
class child(parent):
    def display(self):
        print("This is a child class")
obj=child()
obj.show()
obj.display()'''

#Hybrid Inheritance
class A:
    def method_A(self):
        print("Methos A")
class B(A):
    def method_B(self):
        print("Methos B")
class C(A):
    def method_C(self):
        print("Methos C")
class D(B,C):
    def method_D(self):
        print("Methos D")
obj=D()
obj.method_A()
obj.method_B()
obj.method_C()
obj.method_D()
