#Decorator function which expects a function as an argument
def mydecorators(sayhello):
    #inner wrapper function
    def wrapper():
        print("something happens before calling decorator")
        sayhello()# function call
        print("something happens after calling decorator")
    def test():
        print("test")
    return wrapper #just returns it
#the function we pass as an argument to above function
def say_hello():
    print("hello world")
a=mydecorators(say_hello)# creating a object from function
a()#this also becomes a function so executing it

##The above code is great but main thing is there is a shortcut using syntactic sugar
##to make it short

def decorators(sayhello):
    def wrapper():
        print("a")
        sayhello()
        print("b")
    def test():
        print("test")
    return wrapper
#by adding @decorators we are telling myworld function to be passed to decorators(myworld) already
##instead of writing this whole logic a=decorators(myworld)
@decorators
def myworld():
    print("Hello World")
myworld()# we can directly call this now
