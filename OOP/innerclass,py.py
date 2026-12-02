class Outerclass:
    def __init__(self,name):
        self.name=name
    class Innerclass:
        def __init__(self,age):
            self.age=age
        def display(self):
            print(f"age is {self.age}")
            print(f"name is {outer.name}") ##accessing outer-class inside inner class
outer=Outerclass("Subhasis")
inner=outer.Innerclass(26) #accessing inner class outside
inner.display()