arr=[1,2,3,4,5,4,2,2,5,6,5]
def hashing(arr):
    if not arr:
        return 0
    freq={}
    for i in arr:
        freq[i]=freq.get(i,0)+1
    return freq
freq=hashing(arr)
def dict_iterator(arr,freq):
    if not arr:
        return 0
    max_count=freq[arr[0]]
    best_key=arr[0]
    for key,count in freq.items():
        if count>max_count or(count==max_count and key<best_key):
            max_count=count
            best_key=key
    return best_key
print(dict_iterator(arr,freq))