# ****
# ****
# ****
# ****
n=int(input("Enter the value"))
def print1(n):
    for i in range(0,n):
        for j in range(0,n):
            print("* ",end="") # by default end="\n"
            #which prints a new line in python
            #As you are stopping python to move to next line
            #you are using print() to go to net line once inner loop gets finished once
        print()
#print1(n)

# * 0th row has 1 star
# ** 1st row has 2 star
# *** 2nd row has 3 star
def print2(n):
    for i in range(1,n+1):
        for j in range(i):
            print("*",end="")
        print()
#print2(n)

def print3(n):
    for i in range(1,n+1):
        for j in range(n,i-1,-1):
            print("*",end="")
        print()
print3(n)
 #logic
##
# ****
# ***
# **
# *
