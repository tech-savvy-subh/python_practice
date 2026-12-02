# You are given an integer n. You need to return the number of digits in the number.
#
# The number will have no leading zeroes, except when the number is 0 itself.
#
# Example 1:
# Input: n = 4
#
# Output: 1
#
# Explanation: There is only 1 digit in 4.
#
# Example 2:
# Input: n = 14
#
# Output: 2
#
# Explanation: There are 2 digits in 14.

def count(n):
    if n == 0:
        return 1
    n=(abs(n))
    count=0
    while n>0:
        n//=10
        count+=1
    return count
print(count(-1434))