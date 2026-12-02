##encpasulation is basically hiding data inside a class
##keeping properties(data) and method inside a class, decides how data can be accessed outside a class
##this way you can keep your data inside a class private
class Myclass:
    def __init__(self,age,name,salary):
        self.age=age
        self.__name=name ##using doublescore before the arg makes it private
        self._salary=salary ##this is a protected convention in python but we should not use this
    def get_age(self):
        return self.age
    def get_name(self): ##using a getter method you can access private properties
        return self.__name
    def set_name(self,name): ##using a setter method you can hide the data
        if isinstance(name, str):
            self.__name=name
        else:
            print("Don't pass empty strings")
m1=Myclass(27,"Jishu","1l")
print(m1.age)
print(m1._salary) #using singlescore private properties can be accessed but we should not
#print(m1.name) #this will throw error that it has no attribute called name
print(m1._Myclass__name) #name mangling , this way we can access private properties but we should not
print(m1.get_age())
print(m1.get_name())
m1.set_name("Subhasis") #changing the private property value
print(m1.get_name())