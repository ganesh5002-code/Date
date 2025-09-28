# making all the months in a year using the calendar module
import calendar # importing a calendar
yy = 2025
for months in range(1, 13):
    print(calendar.month(yy, months))
