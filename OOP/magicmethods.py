class Myclass:
    def __init__(self,name): #this runs automatically when an object is initialized
        self.name = name
    def __str__(self): #this is a magic method which helps format strings
        #also this runs automatically when an object gets printed
        return f"my name is {self.name}"
c1= Myclass("Jishu")
print(c1)