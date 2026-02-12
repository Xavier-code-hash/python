num1 = int(input('Enter a number: '))
num2 = int(input('Enter another number: '))
arithmetic_symbol = input("Enter operator: ")

def result_outcome():
    if arithmetic_symbol == '+':
        result = num1 + num2
        print(f'Your result is {result}')
        return result

    elif arithmetic_symbol == '-':
        result = num1 - num2
        print(f'Your result is {result}')
        return result
    elif arithmetic_symbol == '*':
        result = num1 * num2
        print(f'Your result is {result}')
        return result
    elif arithmetic_symbol == '/':
        result = num1 / num2
        print(f'Your result is {result}')
        return result
    elif arithmetic_symbol == '%':
        result = num1 % num2
        print(f'Your result is {result}')
        return result
    elif arithmetic_symbol == '^':
        result = num1 ** num2
        print(f'Your result is {result}')
        return result
    else:
        result = num1 + num2
    print(f'Your result is {result}')
    return result
result_outcome()
result_test = 10000 - result_outcome()
print(f'Your test result is {result_test}')
# set_value = 100
# if result < 100:
#     result_gap = set_value - result
#     print(f"Value is less than 100 by {result_gap}  ")
# elif result == 100:
#     print("Value equals 100")
# elif result >= 100:
#     result_increase = result - set_value
#     print(f'Your sum exceeds a 100 by {result_increase}')