# def fibonacci(n):
#     if(n<=1):
#         return n
#     else:
#         return fibonacci(n-1)+fibonacci(n-2)
# print(fibonacci(4))
# def fibonacci(n):
#     sequence=[0,1]
#     for i in range(2,n):
#         next_num= sequence[-1]+sequence[-2]
#         sequence.append(next_num)
#     return sequence[:n]
# print(fibonacci(5))

def fib():
    a,b=0,1
    while True:
        yield a
        a, b = b,a+b
gen=fib()
for i in range(20):
    print((next(gen)))