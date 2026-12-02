def hashing(str):
    if not str:
        return 0
    freq=[0]*26 # [0,0,0,..,0]
    for i in range(len(str)):
        freq[ord(str[i])-ord('a')]+=1 #ord is used here to fetch the ascii value of each alphabet
    return freq

str='abcd'
freq=hashing(str)
def search(char,strs):
    if 0<=ord(char)-ord('a')<26:
        return strs[ord(char)-ord('a')]
    return 0
print(search('a',freq))

# a->97 --> ord(a)-ord(a)-->0
# b->98 --> ord(b)-ord(a)-->1
# c->99 --> ord(c)-ord(a)-->2
# d->100 -->ord(d)-ord(a)-->3
# 
# A-65
# B-66
# C-67
# D-68

