def selection_sort(arr):
    n= len(arr)
    for i in range(n-1):
        min_index=i
        for j in range(i+1,n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]
    return arr
print(selection_sort([1,10,3,8,9,4,6]))

#T.c: o(n^2)--> same formula as bubble sort but best worst avg case is same here
#s.c: o(1)