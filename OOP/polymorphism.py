# we know polymorphism means many forms.
#In programming, it refers to functions/operators/methods with same name can be executed on diff classes or objects
a= "hello world"
b=("x","y","z")
c={
    "a": 5,
    "b": 6
}
print(len(a)) #prints how many characters are there in the string
print(len(b)) # how many items are there in the tuple
print(len(c)) # how many key/value pairs are there
#as you saw len was used differently for each item
#in case of classes also we can achieve this
#in this case all 3 classes have same method name
class car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def details(self):
        print(f"Car brand is {self.brand} and brand is {self.brand}")
    def move(self):
        print("Car moves")
class vehicle(car):
    pass
class flight:
    def move(self):
        print("It flies")
c1=car("Toyota","Fortuner")
v1=car("tata","nexon")
f1=flight()
for item in (c1,v1,f1):
    item.move() #using for loop you can call move method of all objects
for i in(c1,v1): #same goes for object properties as well
    print(i.brand)
    print(i.model)