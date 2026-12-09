numbers = [1,2,3,4,5]

duplicatedNumbers = []

for number in numbers:
    duplicatedNumbers.append(number*2)

print(duplicatedNumbers)

duplicatedNumbersComprehension = [number * 2 for number in numbers] 

print(duplicatedNumbersComprehension)

duplicatedNumbersComprehensionFilter = [number * 2 for number in numbers if number % 2 ==0]
print(duplicatedNumbersComprehensionFilter)