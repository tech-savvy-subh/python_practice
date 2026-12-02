import re
txt ="jishu is bad"
x= re.search("^jishu.*is.*bad$",txt)
# ^ means start with
#.* in between
#$ ends with
if x:
    print("It is a match")
else:
    print("it does not match")