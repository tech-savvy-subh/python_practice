def lcm(n1,n2):
    if n1 ==0 or n2==0:
        return 0
    return abs(n1*n2)// gcd(n1,n2)
def gcd(n1,n2):
    while n2!=0:
        n1,n2=n2,n1%n2
    return n1
print(lcm(-11,6))
# lcm:
# 4 , 6 -->
# 5, 6-->