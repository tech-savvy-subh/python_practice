def reverse(arr):
    left=0
    right=len(arr)-1
    while(left<right):
        arr[left],arr[right]=arr[right],arr[left]
        left+=1
        right-=1
    return arr
print(reverse([1,2,3,4]))


#
# 1 2 3 4
# 4 3 2 1
# 
# arr[0]-->1 --> arr[n-1]
# arr[1]-->2 -->arr[n-2]
# arr[2]-->3 -->arr[n-3]
# arr[3]-->4 -->arr[n-4]