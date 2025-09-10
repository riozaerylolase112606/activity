age = int(input("Enter age: "))
time = int(input("Enter Showtime (24-Hour Format)"))

if age <= 12:
    price = 5
elif age <= 17:
    price = 7
elif age <= 59:
    price = 10
else:
    price = 6

if time < 17:
    price = price * 0.8

print(f"Final Ticket Price: ${price:,.2f}" )
