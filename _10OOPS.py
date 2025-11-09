# Class

class MyCollection: 

    total_Cars = 0

    def __init__(self, Brand, Model):
        # __ is used before the attribute to make it private.
        self.__Brand = Brand
        self.__Model = Model
        MyCollection.total_Cars+=1
        # Getter Method to access private keywords.
    # This is the Example of Instance Method. 
    def get_brand(self):
        return self.__Brand   
    
    # This is the example of Static Method.
    @staticmethod
    def car_info():
        return "This Car is 7 seater SUV"
    # Setter method to set some value to private attribute.

    # Decorator for property
    @property     #this will make it read only and hide from other places it will only be accessible thorugh this method.
    def Model(self):
        return self.__Model

    def setter_brand(self, new_brand):
        self.__Brand = new_brand
# Self is working similar to this keyword in other programming languages.
    def full_name(self):
        return f"{self.__Brand} {self.__Model}"
    
    def Fuel_Type(self):
        return "Petrol or Deisel"


# MyCar is the Object of MYCollection Class:-
MyCar = MyCollection('Toyota', 'Corolla')

print(MyCar.get_brand())
print(MyCar.Model)

print(MyCar.full_name())

# Inheritance:- Whatever you inherit from the parent .
class ElectricCollection(MyCollection):

    def __init__(self,brand,model,Battery):
        super().__init__(brand,model)  # Supper keyword is used to call the parent class constructor and inherit the properties.
        self.Battery = Battery
    def Fuel_Type(self):
        return "Electric"    

My_Harrier = ElectricCollection('TATA','Harrier.EV','85kV')

print(My_Harrier.Battery)
print(My_Harrier.full_name())

# Encapsulation:- Hiding the Data inside (Similar in Capusle everyone see its outside no one checks whats inside the Capsule),
                #   And provide getter method to read the data.
# Calling getter method.
print(MyCar.get_brand())

# Setter methods., It is not forced in Python like in Java and C++.


# Polymorphism:- with same method you can perform different tasks.
# Ex we can call Fuel_type in both Car and Electric Car class but it will give different output.

safari = MyCollection("TATA","Safari")
print(safari.Fuel_Type())
punch = MyCollection("TATA", "Punch")
print(punch.Fuel_Type())
print(My_Harrier.Fuel_Type())
# print(safari.total_Cars)


# Class Variables and Instance Variables:-
print(safari.total_Cars)

# Static Method:- 
# A static method is a method that belongs to a class, not to an instance (object) of the class.
# It does not need access to instance data (self)
# It does not need access to class data (cls)
# It is used for utility/helper functions that are logically related to the class.

# You define a static method using the @staticmethod decorator.
safari_info = MyCollection.car_info()
print(safari_info)  # this is the way to call from Object.
print(MyCollection.car_info())  # This is the way to call from Class.


#  Decorators:- 

# A decorator in Python is just a function that:
# Takes another function as input,
# Adds extra functionality,
# And returns a new function (without changing the original function’s code).
# You can think of it like wrapping another function — giving it some extra behavior.




# isinstance.

# print(isinstance(safari, MyCollection))
# print(isinstance(safari, ElectricCollection))
# print(isinstance(My_Harrier, ElectricCollection))
# print(isinstance(My_Harrier, MyCollection))

class Battery:
    def batter_info(self):
        return "this is Battery"

class Engine:
    def engine_info(self):
        return "This is Engine"

# The pass statement in Python is a no-operation (no-op) statement.
# That means it does nothing — it’s just a placeholder used when a statement is syntactically required, but you don’t want to write any code yet.

# Inherit from Diffrent Classes.

class HybirdCar(MyCollection,Battery,Engine):
    def __init__(self,brand,model,battery,engine):
        MyCollection.__init__(self,brand,model)
        self.Battery = Battery
        self.Engine = Engine
