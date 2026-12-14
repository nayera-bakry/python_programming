def calculate_average(numbers):
    if len(numbers) == 0:
        return "Empty list"
    total = sum(numbers)
    average = total / len(numbers)
    return average
result1 = calculate_average([10, 20, 30])
result2 = calculate_average([5, 15])
result3 = calculate_average([])

print(result1)
print(result2)
print(result3)