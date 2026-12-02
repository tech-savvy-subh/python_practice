def mergesort(arr,low=0,high=None):
    if high is None:
        high = len(arr) - 1
    if low>=high: return arr
    mid=(low+high)//2
    mergesort(arr,low,mid)
    mergesort(arr,mid+1,high)
    return merge(arr,low,mid,high)
def merge(arr,low,mid,high):
    mid=(low+high)//2
    left=low
    right=mid+1
    temp=[]
    while left<=mid and right<=high:
        if arr[left]<arr[right]:
            temp.append(arr[left])
            left+=1
        else:
            temp.append(arr[right])
            right+=1
    while left<=mid:
        temp.append(arr[left])
        left+=1
    while right<=high:
        temp.append(arr[right])
        right+=1
    for i in range(low,high+1):
        arr[i]=temp[i-low]
    return arr
print(mergesort([1,10,2,3,5,8,9,4,7,6]))
