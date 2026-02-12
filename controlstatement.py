# number = int(input("Enter a number: "))
#
# if number % 2 == 0:
#     print(f"{number} is even")
# else:
#     print(f"{number} is odd")
#
#
# marks = int(input("Enter marks: "))
#
# if marks >= 90:
#     print(f"Grade is A with: {marks} marks")
# elif marks >= 80:
#     print(f"Grade is A- with: {marks} marks")
# elif marks >= 70:
#     print(f"Grade is B+ with: {marks} marks")
# elif marks >= 60:
#     print(f"Grade is B with: {marks} marks")
# elif marks >= 50:
#     print(f"Grade is B- with: {marks} marks")
# elif marks >= 40:
#     print(f"Grade is C- with: {marks} marks")
# else:
#     print(f"Grade is D with: {marks} marks")

num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
num3 = int(input("Enter another number: "))
if num1 > num2 and num3:
    print(f"First number {num1} is greater than both {num2} and {num3}")
elif num2 > num1 and num3:
    print(f"Second number {num2} is greater than both {num1} and {num3}")
elif num3 > num1 and num2:
    print(f"Third number {num3} is greater than both {num1} and {num2}")
else:
    print("None is greater than the other number")