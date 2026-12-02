def odd_count(arr):
    n=len(arr)
    count=0
    for i in range(n):
        if arr[i]%2 !=0:
            count+=1
    return count
print(odd_count([1,3,5,6,8,7]))
            