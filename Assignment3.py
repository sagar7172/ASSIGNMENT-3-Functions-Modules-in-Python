# Task 1: Calculate Factorial Using a Function
import math

def factorial(n):
    if n < 0:
        return "Please enter a positive integer"
    elif n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

num = int(input('Enter a number: '))
print('Factorial of' , num ,  'is :', factorial(num))


# Task 2: Using the Math Module for Calculations
number = int(input('Enter a number: '))
print('square root : ', math.sqrt(number))
print('Logarithm : ', math.log(number))
print('Sine: ', math.sin(number))


