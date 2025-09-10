light = input("Enter traffic light color (red, yellow, green): ").lower()
time = int(input("Enter time (0-23): "))

if light == "red":
    if time >= 22 or time <= 5:
        print("Stop and wait quietly")
    elif time >= 6 and time <= 21:
        print("Stop and wait")
elif light == "yellow":
    print("Prepare to stop")
elif light == "green":
    print("Go")
else:
    print("Invalid input")