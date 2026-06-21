user_input = int(input("Enter a number: "))

odd_numbers = [num for num in range(user_input) if num % 2 != 0]

even_numbers = [num for num in range(user_input) if num % 2 == 0]

print(f"Odd numbers under {user_input}: {odd_numbers}")
print(f"Even numbers under {user_input}: {even_numbers}")

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("\nOriginal fruits list:", fruits)
print("Updated fruits list:", capitalized_fruits)