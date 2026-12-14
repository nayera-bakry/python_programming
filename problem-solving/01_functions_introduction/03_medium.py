def classify_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"
result1 = classify_number(10)
result2 = classify_number(-5)
result3 = classify_number(0)

print(result1)
print(result2)
print(result3)