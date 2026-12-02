#Input:  [-3, -2, -1, 0, 1, 2, 3, 4]

def square_sort(arr):
    #sorting the array based on the key, but it is not updating the existing values
    # inside the array
    return sorted(arr, key= lambda x:x**2)
print(square_sort([-3, -2, -1, 0, 1, 2, 3, 4]))
