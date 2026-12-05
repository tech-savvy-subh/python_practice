def hashing(arr):
    if not arr:
        return 0
    freq={}
    for nums in arr:
        freq[nums]=freq.get(nums,0)+1
    return freq
def search(num,search_arr):
    freq=hashing(search_arr)
    return freq.get(num,0)
print(search(2,[1,2,3,4,25,5,2]))
print(hashing([1,2,3,4,25,5,2]))
    