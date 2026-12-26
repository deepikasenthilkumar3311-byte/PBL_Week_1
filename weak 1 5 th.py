n = int(input("Enter number of employees: "))

for i in range(1, n + 1):

    print("Employee:", i)

    name = input("Enter employee name: ")
    basic_salary = float(input("Enter basic salary: "))

    if basic_salary < 0:
        print("Invalid salary")
        continue

    if basic_salary >= 50000:
        hra = basic_salary * 0.20
        da = basic_salary * 0.15

    elif basic_salary >= 30000:
        hra = basic_salary * 0.15
        da = basic_salary * 0.10

    else:
        hra = basic_salary * 0.10
        da = basic_salary * 0.05

    gross_salary = basic_salary + hra + da

    print("Employee Name:", name)
    print("Basic Salary:", basic_salary)
    print("HRA:", hra)
    print("DA:", da)
    print("Gross Salary:", gross_salary)
