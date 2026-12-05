def hashmap(str):
    freq={}
    for ch in str:
        freq[ch]=freq.get(ch,0)+1
        # actually freq[ch] and freq.get(ch) is same but when the key does not exist it behaves differently
        #even if key does not exist freq.get(ch,0) will give 0 instead of error
    return freq
def search(ch,str):
    a=hashmap(str)
    return a.get(ch,0) #if key does not exist return 0
print(search('a',"jishu"))
#t.c-->o(n)
#s.c-->o(k)
#k is number of unique distinct element in input string
