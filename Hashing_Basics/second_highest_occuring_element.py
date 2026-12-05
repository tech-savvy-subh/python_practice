def hashing(arr):
    if len(arr)<1:
        return -1
    freq={}
    for i in arr:
        freq[i]=freq.get(i,0)+1
    return freq
arr=[1,2,3,4,5]
freq=hashing(arr)
def search_second_highest_occurrence(arr,freq):
    if len(arr)<=1:
        return -1
    first_max_count=0
    first_best_key=float('inf')
    second_max_count=0
    second_best_key=float('inf')
    for key,count in freq.items():
        if count > first_max_count:
            second_max_count,second_best_key=first_max_count,first_best_key
            first_max_count,first_best_key=count,key
        elif count==first_max_count:
            if key<first_best_key:
                first_best_key=key
        elif count>second_max_count or(count==second_max_count and key<second_best_key):
            second_max_count=count
            second_best_key=key
    if second_max_count == 0:
        return -1
    if first_max_count==second_max_count:
        return -1
    return second_best_key
print(search_second_highest_occurrence([1, 2, 3, 4, 5], hashing([1, 2, 3, 4, 5])))  # -1 (all tie at 1)
print(search_second_highest_occurrence([5, 5, 2], hashing([5, 5, 2])))              # 2
print(search_second_highest_occurrence([1, 2, 3, 4, 5, 4, 2, 2, 5, 6, 5],
      hashing([1, 2, 3, 4, 5, 4, 2, 2, 5, 6, 5])))
            
