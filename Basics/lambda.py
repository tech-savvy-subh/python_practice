def func(n):
    x = lambda a,b:(a+b)*n
    return x
vary=func(2)
varz= func(4)
print(vary(11,12))
print(varz(11,12))

# print(type(vary))ll