n = int(input("Enter number of products: "))

total = 0

for i in range(1, n + 1):

    print("Product:", i)

    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    if price < 0 or quantity < 0:
        print("Invalid input")
        exit()

    amount = price * quantity

    total = total + amount

    print("Product Name:", name)
    print("Product Amount:", amount)

if total >= 5000:
    discount = total * 0.20

elif total >= 3000:
    discount = total * 0.10

elif total >= 1000:
    discount = total * 0.05

else:
    discount = 0

final_amount = total - discount

print("Total Amount:", total)
print("Discount:", discount)
print("Final Bill:", final_amount)
