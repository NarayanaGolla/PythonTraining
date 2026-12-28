import datetime


#mytime = datetime.time(2,20)
#mytime = datetime.time(13,20 , 1, 20)
#mydatetime = datetime(2021 , 10,3 , 14 , 20 , 1)
 #2021-10-03 14:20:01
# mytime = datetime.date.today()
# print(mytime.minute)
# print(mytime.hour)
# print(mytime.microsecond)

# print(mytime.year)
# print(mytime.month)
# print(mytime.day)
#
# print(mytime.ctime())
#print(mydatetime) #2021-10-03 14:20:01
#mydatetime = mydatetime.replace(year=2020)
#print(mydatetime) #2020-10-03 14:20:01

from datetime import datetime

mydatetime = datetime(2021 , 10, 3 , 14, 20 , 1)
print(mydatetime) #2021-10-03 14:20:01

from datetime import date
date1 = date(2021 , 11, 3)
date2 = date(2020 , 11, 3)


datetime1 = datetime(2021 , 11, 3 , 22, 0 )
datetime2 = datetime(2020 , 11, 3 , 12, 0 )