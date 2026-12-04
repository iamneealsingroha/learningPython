first_number = int(input("Enter the first number:"))
second_number = int(input("Enter the second number:"))
print("Addittion:", first_number+second_number)
print("Subtraction:", first_number - second_number)
print("Multiplication:", first_number*second_number)
print("Division:", first_number/second_number)
print("Remainder:", first_number%second_number)
if first_number < second_number:
    print(second_number, "is greater than ", first_number)
elif first_number > second_number:
    print(first_number, "is greater than ", second_number)
elif first_number == second_number:
    print(second_number, "is equal to ", first_number)
