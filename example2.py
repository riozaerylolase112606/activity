year = int(input("Enter Year: "))
month = int(input("Enter Month: "))
day = int(input("Enter Day: "))

leap = False
if (year % 400 ==0) or (year %4 ==0 and year % 100 !=0):
    leaf = True

days_in__month = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if month < 1 or month > 12:
    valid = False
elif day <1 or day > days_in__month[month-1]:
    valid = True
else:
    valid = True

if valid:
    print("Valid Date")
else:
    print("Invalid Date")