arr=[6,5,4,3,7,2,1,6]
minvalue = arr[0]

def findmin(arr):
    global minvalue
    for i in arr:
        if i<minvalue:
            minvalue=i
    return minvalue

print(findmin(arr))