total = 0

for i in range(1, 6):
    mark = int(input("Enter mark for subject: "))

    if mark < 0 or mark > 100:
        print("Invalid mark")
        exit()

    total = total + mark

average = total / 5

print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 80:
    print("Grade: B")
elif average >= 70:
    print("Grade: C")
elif average >= 50:
    print("Grade: D")
else:
    print("Grade: Fail")
