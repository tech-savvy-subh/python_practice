class People:
    person="Jishu" #class properties, by default inherited by objects
    def __init__(self,name): #instance /object properties
        self.name=name
    def print(self):
        print("His name is ",self.name)
p1=People("Subh")
p1.city="Hyd" #you can add new properties as well
p1.print()
print(p1.person)
p1.person="Subhasis" #you can update values of class properties
print("His real name is "+p1.person +" and he lives in "+p1.city)
