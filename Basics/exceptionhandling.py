#print(x) #this will rais direct error x is not defined
x=40
try:
    print(x) #this will not print the error x is not defined
    #try block raises exception
except NameError:
    print("variable x is not defined") #if try block raises specific NameError, this will get executed
except: #except block executes it
    print( "exception raised, x is not defined") #instead print this
else:
    print("Nothing went wrong") #if nothing goes wrong it will print this
finally:
    print("This is finally the closure") #this will print regardless of try block raising an error
    #it will close the block with this statement useful for object cleanups.

if x<60:
    raise Exception("No Values less than 60") #This is to raise what type of exception to mention

y= "hello"
if not type(y) is int:
    raise TypeError("should be integer") #this will raise typeerror exception