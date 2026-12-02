import sys
def withoutgenerators():
    list=[]
    i=1
    while(i<=200):
        list.append(i)
        i+=1
    return list
print(withoutgenerators())
print(sys.getsizeof(list))

def generator():
    i=1
    while(i<=200):
        yield i
        i+=1
x=generator()
#while using generator if u apply list this is not optimal way of using because we started at the first place
#to get rid of lists
# print(list(generator()))
# print(sys.getsizeof(list(generator())))

#optimized way of doing
for i in range(200):
    print(next(x))
print(sys.getsizeof(x))
