#Inheritance means when a class inherits all the properties and methods from another class
#There is a base class from where a child class inherits
class Parent:
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname
    def name(self):
        print(f"My full name is {self.fname} {self.lname}")
class Child(Parent): #u refer parent class to child class
    pass #this is passed cause i don't any functionality in child class
p1=Parent("Subhasis","Mandal")
c1=Child("Tanay","Mandal")
p1.name()
c1.name()

class Teacher:
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname
    def fullname(self):
        print(f"My Teacher's fullname is {self.fname} {self.lname}")
class Student(Teacher):
    ##if u use __init__ in child class it overrides parent class __init__()
    # but u still wanna keep parent class init and use a child class __init__ as well
    #Here how you do it this way
    def __init__(self,fname,lname,year):
        Teacher.__init__(self,fname,lname) #you mention it this way to inherit init from parent class
        #There is another way
        #super().__init__(fname,lname) #using super() method u can do the same without mentioning the name
        #of the parent class it basically binds the instance of parent class to child class so you don't have to
        #pass the self keyword in the beginning og the args unlike the naming Student class normal function call
        self.year=year #additonal param u can define in child class
    def details(self):
        print(f"The name of the student is {self.fname} {self.lname} and graduation year is {self.year}")
t1=Teacher("Pradip", "Mallick")
t1.fullname()
s1=Student("Subhasis","Mandal",2021)
s1.details()
