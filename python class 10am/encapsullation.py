class car:
    def __init__(self,make,model,year):
        self.__make=make
        self.__model=model
        self.__year=year
    def start_engine(self):
        self.__is_started=True
        print("Engine started")
    def stop_engine(self):
        self.__is_started=False
        print("Engine stopped")
    def get_make(self):
        return  self.__make
    def get_model(self):
        return self.__model
    def get_year(self):
        return self.__year
my_car=car("Toyoto","camy","2020")
print("MAKE:",my_car.get_make())
print("MODEL:",my_car.get_model())
print("YEAR:",my_car.get_year())
my_car.start_engine()
my_car.stop_engine()