import datetime 
import time
from datetime import date
import calendar
''' 
   https://flexiple.com/python/python-timestamp
   
   Memorial Day - The last monday of May
   Presedant Day - The third Monday of Februray
   Labour Day - The First Monday of September
   Martine Luter Day - Third Monday of January
   Thanksgiving Day - The Third Thuresday of November
   X-max - 25th of December
   Vetrans Day - 11th of November
   New Year - 1st of January


   New Year’s Day January 1
   Martin Luther King’s Birthday 3rd Monday in January
   Washington’s Birthday 3rd Monday in February
   Memorial Day last Monday in May
   Juneteenth National Independence Day June 19
   Independence Day July 4
   Labor Day 1st Monday in September
   Columbus Day 2nd Monday in October
   Veterans’ Day November 11
   Thanksgiving Day 4th Thursday in November
   Christmas Day December 25
'''
#Get the current date and time 
ct = datetime.datetime.now()
print("\nCurrent Date and time = ", ct)
#Get timestamp 
ts = ct.timestamp()
print("TimeStamps = ", ts)

ts = time.time()
print("TimeStamp = ", ts)
tsdata = 1326244364

#Get the date from timestamo
dt = datetime.datetime.fromtimestamp(ts)

print("Date and time from timestamp = ", dt)
d1 = datetime.date.fromtimestamp(ts)

print("\nDate from datetime module = ", d1)
print("Year = ", d1.year)
print("Month = ", d1.month)
print("Day = ", d1.day)

d2 = datetime.date.fromtimestamp(tsdata)
print("\nDate from datetime module = ", d2)
print("Year = ", d2.year)
print("Month = ", d2.month)
print("Day = ", d2.day)

d = date.fromtimestamp(ts)
print("\nDate = " , d)

print("year = ", d.year)
gmt = time.gmtime()
ts = calendar.timegm(gmt)
print(gmt)
print(ts)

datetime_object = datetime.datetime.fromtimestamp(1719438459.428048)

print(datetime_object)

#print(calendar.calendar(2020))

for day in calendar.day_name:
    print(day)
   
# this loop display list of first monday of month of a given year  
for month in range(1, 13):
   mycal = calendar.monthcalendar(2020, month)
   weekLength = len(mycal)
   print(weekLength)
   
   week1 = mycal[0]
   week2 = mycal[1]
   week3 = mycal[2]
   week4 = mycal[3]
   week5 = mycal[4]
   if len(mycal) == 0:
      week6 = mycal[5]

   #if the day is present in the first week (first monday, second monday third monday and fourth moday) then all monday of the month are in that order
   # if the day is not present in the first week (first monday, second monday, third monday and fourth moday) then all moday are looked after the first week
   if week1[calendar.MONDAY] != 0:
      first_monday = week1[calendar.MONDAY]
      second_monday = week3[calendar.MONDAY]
      third_monday = week4[calendar.MONDAY]
      fourth_monday = week5[calendar.MONDAY]
      if len(mycal) == 0:
         fivth_monday = week6[calendar.MONDAY]
     
   else:
      first_monday = week2[calendar.MONDAY]
      second_monday = week3[calendar.MONDAY]
      third_monday = week4[calendar.MONDAY]
      fourth_monday = week5[calendar.MONDAY]
      if len(mycal) == 0:
         fivth_monday = week6[calendar.MONDAY]
      
      print(first_monday)
      print(second_monday)
      print(third_monday)
      print(fourth_monday)
      if len(mycal) == 0:
         print(fivth_monday)


   #print("%10s: %2d" % (calendar.month_name[month], holiday))
   


