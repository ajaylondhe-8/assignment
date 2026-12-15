import datetime

now=datetime.datetime.now()
print(f"today is day {now.day} of month {now.month} in the year {now.year}")
print(f"years reamaining until 2050 are : {2050-now.year}")