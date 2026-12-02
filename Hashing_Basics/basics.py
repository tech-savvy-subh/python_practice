def hashing(arr):
    if not arr: #if array is empty
        return []
    freq=[0]* (max(arr)+1)
    # return max(arr),freq
    for num in arr: #this loop starts with 0 as freq is an empty list of (max digit of arr+1) 0s
        freq[num]+=1 # 0 becomes 1 , 1 becomes 2 -->max(arr) -->on every iteration
    return freq #returning it ,freq is an array consisting of all the elements count which starts
    # from 0 till the max element in the array 
def search(num,abc):
    if 0<=num<len(abc):
        return abc[num]
    return 0
arr=[1,6,5,9,1,4,9,5]
freq=hashing(arr)

print(hashing([1,6,5,9,1,4,9,5]))
print(search(9,freq))

#M: max element
#N: Total elements in array
#Q: Total search queries.
#T.C: O(M+N+Q) -->Worst Case , best case,average
#s.c: O(M)
