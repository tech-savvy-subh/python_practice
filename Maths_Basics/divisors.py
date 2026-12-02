# how to get all the divisors of a number?
# :
# 6-->[1,2,3,6]
# 8-->[1,2,4,8]
#  
# the number itself and 1 are already part of the array as first and last element.
# 
# take a temp array
# place temp[0]=1, temp[n-1]=num
# place other divisors in bw

def divisors(num):
    temp=[]
    for i in range(1,num+1):
        if num % i==0:
            temp.append(i)
    return temp
print(divisors(6))

##optimized
def optimized_div(num):
    small =[]
    large=[]
    i=1
    while i*i<=num:
        if num % i==0:
            pair = num // i
            small.append(i)
            if i !=pair:
                large.append(pair)
        i+=1
    return small+ large[::-1]
print(optimized_div(6))