# 1st step: input array
# Test case 1:
# [1,10,3,8,9,4,6]
# logic is you compare first element with next element and if the second is bigger second becomes first and third becomes
# second basically the pair.
# so for first iteration our goal is to move the highest element at the end of the array
# array size is : 7 , whenever array size is n compaison will run n-1 times.
# so here comparison will run 6 times for one iteation to move the largest number at the end.
# but does it solve the problem?
# : No , cause we want to sort the array which means all the large numbers at the end and all the small numbers in teh beging.
# which means an outer iteration is not enough we need the inner as well which runs one less value everytime it runs,
# for that (n-i-1) is the best choice to run the loop.
# for outer it is n-1
# post first iteration:
# [1,3,8,9,4,6,10]

def bubble_sort(arr):
    n=len(arr)
    swapped = False
    for i in range(n-1):
        for j in range(n-i-1):
            if arr[j]> arr[j+1]:
                arr[j],arr[j+1]= arr[j+1],arr[j]
                swapped = True #even if there is a single swap array is not sorted
            else:
                continue
        if not swapped: #if there is no swap that means array is already sorted so break it
            break
    return arr
print(bubble_sort([1,10,3,8,9,4,6]))

# T.C: (n-1)+(n-2)+(n-3).......+2+1+0
# (k(k+1))/2= ((n-1)* n)/2= (n^2)/2 -n/2 = n^2
#S.C is o(1) as no additional auxiliary space was taken


