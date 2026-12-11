seconds = int(input("Enter amount of seconds: "))

print("Entered seconds:", seconds)

minutes = seconds // 60
rem_seconds = seconds % 60
if rem_seconds > 0:
    print(minutes,"minutes and", rem_seconds,"seconds")
else:
    print("Minutes:", minutes)