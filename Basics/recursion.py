def myfunc(n):
    if n<=0:
        return "None"
    else:
        print(n)
        myfunc(n-1)
myfunc(5)

def factorial(n):
    if n ==0 | n ==1:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5))

#fibonacci
#0,1,1,2,3,5,8,13
def fibonacci(n):
    if(n<=1):
        return n
    else:
        return fibonacci(n-1)+ fibonacci(n-2)
print(fibonacci(5))

