#   C1 C2 C3 C4 C5
# R1 1  1  1  1  1
# R2 2  1  2  4  8
# R3 3  1  3  9  27
# R4 4  1  4  16  64
# R5 5  1  5  25  125
n=int(input("give the value"))
for i in range(1,n+1):
    print(i,end="")
    for j in range(0,n-1):
        print(i**j,end="")
    print()
# the first row print is from outer loop (line 9 print(i,end="")
#so iteration is basically (1,2,3,4,5) to the power(0,1,2,3)-->you may ask why?
#logic for that is for outerloop (1,n+1) and (0,n-1) for inner

# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
# 
for i in range(1,n+1):
    for j in range(1,i):
        print(j,end="")
    print()
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
for i in range(0,n+1):
    for j in range(0,i):
        print(i,end="")
    print()