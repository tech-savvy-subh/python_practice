import math
def isPrime(num):
    if num<=1:
        return False
    if num<=3:
        return True
    i=2
    while i*i <=num:
        if(num %i)== 0:
            return False
        i+=1
    return True
          
def range_prime(n):
    count=0
    if n<=1:
        return 0
    for i in range(2,n+1):
        if isPrime(i):
            count+=1
            print( i , end=" ")
    return count
range_prime(10)
            
