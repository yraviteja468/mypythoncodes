class Employee:
    def setnumberworkinghours(self):
        self.setnumberworkinghours=40
    def displaynumberofworkinghours(self):
        print(self.setnumberworkinghours)
class Trainee(Employee):
    def setnumberworkinghours(self):
        self.setnumberworkinghours=45
    def resetnumberofworjinghours(self):
        super().setnumberworkinghours()
emp=Employee()
trainee=Trainee()
emp.setnumberworkinghours()
print("Number of working hours of emp:",end="")
emp.displaynumberofworkinghours()
trainee.setnumberworkinghours()
print("Number of working hours of empa who are getting trained:",end="")
trainee.displaynumberofworkinghours()
trainee.resetnumberofworjinghours()
print("Number working hour has been reset:",end="")
trainee.displaynumberofworkinghours()
 #super is a built_in funcation used call a parent class.
