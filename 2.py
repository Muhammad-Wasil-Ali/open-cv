numbers = []
total = 0

for i in range(5):
    num = int(input(f'Enter number "{i+1}": '))
    total += num
    numbers.append(num)

print("Numbers entered:", numbers)
print(f"Sum = {total}")
print(f"Average = {total / len(numbers)}")
