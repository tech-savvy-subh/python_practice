def insertion_sort(arr):
    n=len(arr)
    for i in range(1,n): #first item we are considering as sorted
        insert_index=i #inserting index for current_value at correct position
        current_value=arr.pop(i) #this is for placing the value at correct positon
        for j in range(i-1,-1,-1): #loop in reverse and sort a portion of the array and move on until it's sorted
            if arr[j]> current_value:
                insert_index=j
        arr.insert(insert_index,current_value)
    return arr
print(insertion_sort([10,9,8,7,3,2,1]))

##