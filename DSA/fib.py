# def fibonacci(n):
#     var1,var2= 0,1
#     for newfib in range(n+1):
#         newfib=var1+var2
#         var2=var1
#         var1=newfib
#     return newfib
# print(fibonacci(5))

n=int(input("Enter the number:"))
def fib_curr(n):
    if n<=1:
        return 1
    else:
        return fib_curr(n-1)+ fib_curr(n-2)
print(fib_curr(n))
