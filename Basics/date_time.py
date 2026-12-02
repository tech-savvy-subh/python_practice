from datetime import datetime
x=datetime.now() #creating a date object
print(x.year)#year
print(x.strftime("%A")) #day
print(datetime(2020,5,6).strftime("%B")) #Month
print(datetime(2020,5,6).strftime("%C")) #Century

