def hashing(arr):
    if not arr:
        return 0
    freq={}
    for i in arr:
        freq[i]=freq.get(i,0)+1
    return freq
arr=[1, 2, 3, 4, 5, 4, 2, 2, 5, 6, 5]
freq=hashing(arr)
def sum_min_max_occurrence(arr, freq):
    if not arr:
        return 0
    max_count=0
    best_key=float('inf')
    min_count=float('inf') #so that min_count never stays 0 (highest possible value)
    min_key=float('inf')
    for key,count in freq.items():
        if count>max_count or(count==max_count and key<best_key):
            max_count=count
            best_key=key
        elif count<min_count or(count==min_count and key<min_key):
            min_count=count
            min_key=key
    return (max_count+min_count)
print(sum_min_max_occurrence(arr,freq))

