def attendance(days, attended):
    percentage = attended / days * 100

    if percentage >= 75:
        return "Eligible"
    else:
        return "Not Eligible"

name = input("Enter employee name: ")
days = int(input("Enter working days: "))
attended = int(input("Enter attended days: "))

print("Employee:", name)
print("Attendance:", attended / days * 100)
print(attendance(days, attended))
print("Thank you")
print("welcome")
