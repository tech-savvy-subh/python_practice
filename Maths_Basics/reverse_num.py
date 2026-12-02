# reverse a number

def reverse(n):
    if n<0:
        sign = -1
    else:
        sign=1
    n=abs(n)
    rev=0
    while n>0:
        digit=n%10
        rev= rev*10+digit
        n//=10
    return rev* sign

print(reverse(121))





# 143 --> 341
# 341