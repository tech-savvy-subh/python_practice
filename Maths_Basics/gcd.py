def gcd(n1,n2):
    while n2!=0:
        n1,n2=n2, n1%n2
    return n1

print(gcd(5,6))
# gcd:-->2
# 1. 4--> 1,2,4
# 2. 6--> 1,2,3,6
# 
# gcd--> common 2 and 3  and 6 but winner is 6
# 1. 6--> 1,2,3,6
# 2. 12-->1,2,3,4,6,12

# common :-> 2 (biggest)
