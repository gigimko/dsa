class Car:
    def __init__(self, brand, color):
        self.__d = {"color": color, "__brand": brand,}
        self.__brand = brand
        self.color = color

    def getProps(self):
        return (self.__brand, self.color)
    
    def get(self, prop):
        return self.__d[prop]
    
class SUV(Car):
    def __init__(self, brand, color, transmission, maxSpeed):
        Car.__init__(self, brand, color)
        self.transmission = transmission
        self.maxSpeed = maxSpeed
    def getProps(self):
        print(self.get("__brand"))
       # return (self.__brand, self.color, self.transmission, self.maxSpeed)
    
exampleCar = Car("Rolls-Royce", "Red")
exampleSUV = SUV("Rolls-Royce", "Blue", "Automatic", "489mph")

print(exampleCar.getProps())
print(exampleSUV.getProps())