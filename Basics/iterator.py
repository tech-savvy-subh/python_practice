# arr=[1,4,5,7,82,9]
# i= iter(arr)
# n=len(arr)
# print(next(i))
# for i in range(n):
#     print(arr[i])
class Myclass:
    def __iter__(self):
        # Must return an iterator (an object that implements __next__).
        # Returning self makes this instance its own iterator.
        self.a = 1
        return self

    def __next__(self):
        # Returns the next value in the sequence on each call;
        # should raise StopIteration when sequence finishes.
        x = self.a
        self.a += 1
        return x

myobj = Myclass()
myiter = iter(myobj)
print(next(myiter))  # 1
print(next(myiter))  # 2