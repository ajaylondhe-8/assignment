class carshowroom:
    def __init__(self,name,location,cars,price):
        self.name=name
        self.location=location
        self.cars=cars
        self.price=price
    def info(self):
        print(f" showroom name: {self.name} \n location: {self.location} \n cars: {self.cars} \n price : {self.price}")

Ajay_Motors=carshowroom("Ajay Motors","Chhatrapati Sambhajinagar","BMW","$50000")
Ajay_Motors.info()
        