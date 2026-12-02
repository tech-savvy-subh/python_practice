# You are given an integer n. Return the value of n! or n factorial.
# 
# Factorial of a number is the product of all positive integers less than or equal to that number.
# 
# Example 1:
# Input: n = 2
# 
# Output: 2
# 
# Explanation: 2! = 1 * 2 = 2.
# 
# Example 2:
# Input: n = 0
# 
# Output: 1
# 
# Explanation: 0! is defined as 1.

# 5 factorial is 5*4*3*2*1
def factorial(n):
    if n ==0 or n==1:
        return 1
    num=1
    while n>1:
        num*=n
        n-=1
    return num
print(factorial(5))

##using recursion
def recursion_factorial(n):
    if n ==0 or n==1:
        return 1
    return n*  recursion_factorial(n-1)
print(recursion_factorial(5))
        