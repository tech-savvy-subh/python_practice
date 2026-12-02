class Myclass:
    def __iter__(self):
        self.a=1
        return self
    def __next__(self):
        if self.a<=20:
            x=self.a
            self.a+=1
            return x
        else:
            raise StopIteration #post 20 the loop stops
myobj=Myclass()
myiter=iter(myobj)
print(next(myiter)) #1 prints 1
for x in myiter:
    print(x)#prints from 1 till 20
        