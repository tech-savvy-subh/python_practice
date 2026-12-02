numbers =[1,2,3,4,5,6]

def doubled():
    double= list(map(lambda x:x *2, numbers))
    #list constructor is converting map object to a list
    return double
print(doubled())

#map without lambda
n=["dog","cat",[1,2,3,4,5]]
print(list(map(len,n))) # here also same

def double_generator():
    return list(map(lambda x:x*2, numbers))
print(double_generator())





