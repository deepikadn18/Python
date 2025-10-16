class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False
    def start(self):
        if not self.is_running:
            print("STARTED!")
            self.is_running = True
        else:
            print("CAR IS RUNNING")
    def stop(self):
        if self.is_running:
            print("STOPED!")
            self.is_running = False
        else:
            print("CAR IS OFF")
my_car = Car("Toyota", "Camry", 2022)
my_car.start()  
my_car.start()  
my_car.stop()  
my_car.stop()   