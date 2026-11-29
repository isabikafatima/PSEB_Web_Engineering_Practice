class Vehicle:
    def __init__(self,color,brand):

        self.brand= brand
        self.color= color

    def action(self):
        print("drive")

class car(Vehicle):
    def __init__(self, color, brand):
        super().__init__(color, brand)

class bike(Vehicle):
    def __init__(self, color, brand):
        super().__init__(color, brand)

    def action(self):
        print("Ride")   
    

car1=Vehicle("Red","honda")
car1.action()

print(car1.color) 
print(car1.brand)      

bike1=bike("black","Yamaha")
bike1.action()
print(bike1.color)
print(bike1.brand)



        



       