number = int(input("Enter a number: "))

numbers = [i for i in range(number)]

odd_numbers = [i for i in numbers if i % 2 != 0]

print("All numbers:", numbers)
print("Odd numbers:", odd_numbers)


fruits = ["apple", "banana", "mango", "orange"]

updated_fruits = [fruit.capitalize() for fruit in fruits]

print("Original fruits:", fruits)
print("Updated fruits:", updated_fruits)
