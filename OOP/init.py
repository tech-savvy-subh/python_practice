class Myclass:
    def __init__(self,age,name): #built in method for every class and gets executed
        # when an object is created
        self.name=name
        self.age=age
myobj1=Myclass(27,"jishu")
print(myobj1.age)
#why init?
#if not init everytime you have to initialize object value yourself like below
class Person:
    pass
p1=Person()
p1.age=27
p1.name="Jishu"
print(p1.age)
#also default values can be set in __init__ method
class Car:
    def __init__(self,price,hp=600): #always remember that non default param will be passed before
        #default parms
        self.hp=hp
        self.price=price
honda=Car("1m")
toyota=Car("2m",500)
print(honda.price,honda.hp)
print(toyota.price,toyota.hp)
#only exception is * keyword and you are explicitly passing args
class Car2:
    def __init__(self,*,price,hp=600,color,seaters): #always remember
#when you pass a bear * in the parameter list, every parameter that follows becomes keyword only
#so then default params can be passed before non default as well
        self.hp=hp
        self.price=price
        self.color=color
        self.seaters=seaters
#this works cause args are being passed explicitly
am=Car2(price="1m",color="Red",seaters="2")
ferrari=Car2(price="2m",hp=800,color="Black",seaters="2")
print(am.price,am.hp,am.color,am.seaters)
print(ferrari.price,ferrari.hp,ferrari.color,ferrari.seaters)