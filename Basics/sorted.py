n= ["apple","banana", "grapes", "guava"]
def sort_strlist():
    return list(sorted(n,key=lambda x: len(x)))
print(sort_strlist())

print (list(sorted(n, key=lambda x: len(x))))