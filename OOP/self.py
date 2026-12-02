#self is a param in python using which u can access any methods or properties inside a class
#also self needs to be the first param for any methods in a class
#self does not need to self u can name it anything
class Myclass:
    def __init__(self,age):
        self.age=age
    def myage(self):
        print(self.age) #we can refer the values of one function to other using self
myobj=Myclass(26)
myobj.myage()

class Myclass2:
    def __init__(myself,name): #self has diff name
        myself.name=name
    def myname(self): #on diff methods u can use diff self names
        print(self.name)
myobj2=Myclass2("Jishu")
myobj2.myname()

class Myclass3:
    def __init__(self,text):
        self.text=text
    def greet(self):
        return "Hello " + self.text
    def hello(self):
        message=self.greet() #referring one function in another using self
        print("Welcome my boi, "+ message )
obj3=Myclass3("Jishu")
obj3.hello()
