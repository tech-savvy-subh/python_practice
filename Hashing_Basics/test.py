#just small or caps case you can subtract ascii value to use less size of array
def hashing(str):
    if not str:
        return 0
    freq=[0]*26 # [0,0,0,..,0]
    for i in range(len(str)):
        freq[ord(str[i])-ord('a')]+=1 #ord is used here to fetch the ascii value of each alphabet
    return freq
def search(char,str):
    freq = hashing(str)
    char=ord(char)-ord('a')
    if 0<=char<len(freq):
        return freq[char]
print(search('j', "jishujj"))


# what about mix where it's ' A B C D involved like "abACD"
# A ->starts at 65
# Z--> ends at 90
# 
# a-->97
# z-->122

##With mix case-->don't subtract ascii value
def mix_hashing(str):
    freq=[0]*256 #size 256 as max element in this array is
    for i in range(len(str)):
        freq[ord(str[i])]+=1
    return freq
def mixsearch(char,str):
    freq_mix = mix_hashing(str)
    if 0<=ord(char)<len(freq_mix):
        return freq_mix[ord(char)]
print(mixsearch("A","AbcadeaA"))
        


