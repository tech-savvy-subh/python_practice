# You are given an integer n. You need to check whether it is an armstrong number or not. Return true if it is an armstrong number, otherwise return false.
# 
# An armstrong number is a number which is equal to the sum of the digits of the number, raised to the power of the number of digits.
# 
# Example 1:
# Input: n = 153
# 
# Output: true
# 
# Explanation: Number of digits : 3.
# 
# 13 + 53 + 33 = 1 + 125 + 27 = 153.
# 
# Therefore, it is an Armstrong number.

def armstrong(n):
    digitcube=0
    n=abs(n)
    original=n
    while(n>0): #153 15 1 
        digit=n % 10 # 3 5  1
        digitcube+=digit ** 3 #27 125 1
        n//=10 #3 5 1
    return digitcube == original
print(armstrong(153))