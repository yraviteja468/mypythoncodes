class movie:
    def __init__(self,title,rating):
        self.title=title
        self.rating=rating
    def display_movie(self):
        print(f"movie title:{self.title},rating:{self.rating}")
fav_movie=movie("F1","9")
fav_movie1=movie("Kantara","9.5")
fav_movie.display_movie()
fav_movie1.display_movie()

class employee:
    def __init__(self,name,designtion,salary=20000):
        self.name=name
        self.designtion=designtion
        self.salary=salary
    def details_emp(self):
        print(f"employee name:{self.name},designtion:{self.designtion},salary:{self.salary}")
emp1=employee("ravi","SDE")
emp2=employee("teja","analyist","30000")
emp3=employee("abhi","coms")
emp1.details_emp()
emp2.details_emp()
emp3.details_emp()
