def partion(arr,high,low):
    pivot=arr[low] #1
    i=low # index 0
    j=high #index 6
    while i<j: #0<6
        while i<high and arr[i]<=pivot : #first bigger element than pivot on left (0<6 & 1<=1 but 10>1)
            i+=1 # i stops at 1st index cause 10 is greater than 1
        while j>=low and arr[j]>pivot: #first smaller element from pivot on right (6>=1 & 4>1,9>1,8>1,3>1,10>1
            # but 1 is not greater than 1)
            #so it stops at index 0
            j-=1
            #but i is greater than j so array stays.
        if i<j:
            arr[i],arr[j]=arr[j],arr[i] #once find swap them else continue
    # at final step the left will be consisting of smaller elements than pivot-->unsorted
    # right will be consisting of bigger elements than pivot-->unsorted
    #one thing is final that pivot is at correct place after switching from the first element with where j stops
    arr[low],arr[j]=arr[j],arr[low]
    return j #we will call it partition index and return it
def qs(arr,low=0,high=None):
    if high is None: high= len(arr) - 1
    if low<high: #if there is a single element no need to sort
        pi=partion(arr,high,low)
        ##using recursion
        qs(arr,low,pi-1) #will sort the left part
        qs(arr,pi+1,high) #will sort the right part
    return arr

print(qs([1,10,3,8,9,4,6]))
print(qs([1,10,2,3,5,8,9,4,7,6]))

#T.C: o(nlogn)-->cause we are dividing the arrays in multiple sub arrays , in best and average cases probably in half
#s.c: o(n) for  call stack recursion but generally we are not using a separate array so o(1)