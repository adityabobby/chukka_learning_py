from datetime import datetime
from datetime import date

now=datetime.now()
print(now)

print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)

dateformat=now.strftime("%d-%m-%Y")
print(dateformat)
print(date.today())