num = int(input("Enter a number: "))

temp = abs(num)

digit_count = 0
digit_sum = 0
digit_product = 1
reverse = 0

for i in range(len(str(temp))):

    digit = temp % 10

    digit_count = digit_count + 1
    digit_sum = digit_sum + digit
    digit_product = digit_product * digit

    reverse = reverse * 10 + digit

    temp = temp // 10

if num < 0:
    reverse = -reverse

print("Number of Digits:", digit_count)
print("Sum of Digits:", digit_sum)
print("Product of Digits:", digit_product)
print("Reverse Number:", reverse)
