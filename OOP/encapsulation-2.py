class Myclass:
    def __init__(self):
        self.result=0
    def __validate(self,num): ##making functions private
        if not isinstance(num,(int,float)):
            return False
        return True
    def add(self,num):
        if self.__validate(num):
            self.result+=num
        else:
            print("Please pass valid numbers")
calc=Myclass()
calc.add(10)
calc.add(5)
print(calc.result)
##print(calc.__validate(5)) ##throw error
