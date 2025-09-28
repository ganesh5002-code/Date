from datetime import date, time, datetime
today = date.today()
now = datetime.now()
print("The date today is:", today)
print("The time right now is:", now)
print(today.year, today.month, today.day)
import calendar
yy = 2025
mm = 9
print(calendar.month(yy, mm))