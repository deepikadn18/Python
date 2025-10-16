class Car:
    def _init_(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False

    def start(self):
        if not self.is_running:
            self.is_running = True
            print(f"{self.year} {self.make} {self.model} has started.")
        else:
            print(f"{self.year} {self.make} {self.model} is already running.")

    def stop(self):
        if self.is_running:
            self.is_running = False
            print(f"{self.year} {self.make} {self.model} has stopped.")
        else:
            print(f"{self.year} {self.make} {self.model} is already stopped.")


# Example usage:
my_car = Car("Toyota", "Corolla", 2020)
my_car.start()
my_car.stop()
