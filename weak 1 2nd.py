customers = int(input("Enter number of customers: "))

for i in range(1, customers + 1):

    print("Customer:", i)

    name = input("Enter customer name: ")
    units = int(input("Enter units consumed: "))

    if units < 0:
        print("Invalid units")
        continue

    if units <= 100:
        bill = units * 1.5

    elif units <= 200:
        bill = (100 * 1.5) + (units - 100) * 2.5

    elif units <= 300:
        bill = (100 * 1.5) + (100 * 2.5) + (units - 200) * 4

    else:
        bill = (100 * 1.5) + (100 * 2.5) + (100 * 4) + (units - 300) * 6

    print("Customer Name:", name)
    print("Units Consumed:", units)
    print("Electricity Bill: Rs.", round(bill, 2))
