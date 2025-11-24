
# Exercise 1: Calculate Area of a Triangle
#
# Write a function named `calculate_area_triangle` that takes the base and height of a triangle and returns the area.
# The area formula is (base * height) / 2.
#
# Examples:
# calculate_area_triangle(10, 5) should return 25.0.
# calculate_area_triangle(7, 3) should return 10.5.
#
# Define your function and call it below.
def calculate_area_triangle(base, height):
    area = (base * height) / 2

    return area
# Decided to try this exercise by getting user input out of curiosity
# It is commented out because I know it is not what was asked to solve
# input() gets text from user
# float() converts text to a decimal number (allows decimals like 10.5)
# base = float(input("Enter the base of the triangle: "))
# height = float(input("Enter the height of the triangle: "))

# CALL function with user's input
# print('Exercise 1:', calculate_area_triangle(base, height))

print('Exercise 1:', calculate_area_triangle(10, 5))
print('Exercise 1:', calculate_area_triangle(40, 20))
print('Exercise 1:', calculate_area_triangle(160, 80))


# Exercise 2: Calculate Simple Interest
#
# Write a function named `simple_interest` that takes principal, rate of interest (as a percentage), and time (years).
# Calculate and return the simple interest using the formula (principal * rate * time) / 100.
#
# Examples:
# simple_interest(1000, 5, 2) should return 100.
# simple_interest(1500, 3.5, 5) should return 262.5.
#
# Define your function and call it to see the result.
def simple_interest(principal, rate, time):
    # principal = initial amount of money
    # rate % = interest rate as percentage
    # time = number of years
    interest = (principal * rate * time) / 100
    return interest



print('Exercise 2:', simple_interest(1000, 5, 2))
 # Returns 100
 
 # Exercise 3: Apply a Discount
#
# Write a function named `apply_discount` that takes a product's price and a discount percentage (from 0 to 100).
# Return the new price after applying the discount.
#
# Examples:
# apply_discount(100, 25) should return 75.
# apply_discount(80, 10) should return 72.
#
# Define your function and call it to display the discounted price.
def apply_discount(price, discount):
    # CALCULATE the discount amount
    # discount / 100 converts percentage to decimal (25% becomes 0.25)
    # price * (discount / 100) gives the discount amount
    discount_amount = price * (discount / 100)
    # CALCULATE new price after subtracting discount
    new_price = price - discount_amount
    return new_price

print('Exercise 3:', apply_discount(100, 25))

# Exercise 4: Convert Temperature
#
# Write a function called `convert_temperature` that takes a
# temperature and a unit ('C' for Celsius, 'F' for Fahrenheit)
# and converts the temperature to the other unit.
# The formula for converting Celsius to Fahrenheit is (Celsius * 9/5) + 32.
# The formula for converting Fahrenheit to Celsius is (Fahrenheit - 32) * 5/9.
#
# Examples:
# convert_temperature(0, 'C') should return 32.0.
# convert_temperature(32, 'F') should return 0.0.
#
# Define the function and then call it below.
def convert_temperature(temp, unit):
    if unit == 'C':
        return (temp * 9/5) + 32
    elif unit == 'F':
        return (temp - 32) * 5/9

print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))
print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(-400, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(10000, 'F'))

# Exercise 4b BONUS: Convert Temperature (with Kelvin added)
def convert_temp_kelvin(temp, from_unit, to_unit):
     # STEP 1: Convert to Celsius first
    if from_unit == 'C':
        celsius = temp
    elif from_unit == "F":
        celsius = (temp -32) * 5/9
    elif from_unit == 'K':
        celsius = temp - 273.15
    # STEP 2: Convert from Celsius to target unit
    if to_unit == 'C':
        return celsius
    elif to_unit == 'F':
        return (celsius * 9/5) + 32
    elif to_unit =='K':
        return celsius + 273.15

print('Exercise 4b :', convert_temp_kelvin(0, 'C', 'K'))
print('Exercise 4b :', convert_temp_kelvin(273.15, 'K', 'F'))

# Exercise 5: Sum to N
#
# Write a function named `sum_to` that takes a single integer n and returns the sum of all integers from 1 to n.
#
# Examples:
# sum_to(6) should return 21.
# sum_to(10) should return 55.
#
# Define the function and then call it below.

def sum_to(n):
    total = 0

    for num in range(1, n + 1):
        # ADD each number to the total
        # += means "add to existing value"
        total += num
    return total


print('Exercise 5:', sum_to(6))

# Exercise 6: Find the Largest Number
#
# Write a function named `largest` that takes three integers as arguments and returns the largest of them.
#
# Examples:
# largest(1, 2, 3) should return 3.
# largest(10, 4, 2) should return 10.
#
# Define your function and test it with different inputs.

def largest(nm1, nm2, nm3):
    # USE built-in max() FUNCTION TO RETURN THE LARGEST NUMBER***
    # max() takes multiple values and returns the biggest one
    return max(nm1, nm2, nm3)



print('Exercise 6:', largest(1, 2, 3))

# Exercise 7: Calculate a Tip
#
# Create a function called `calculate_tip`. It should take the bill amount and the tip percentage (as a whole number).
# The function should return the amount of the tip.
#
# Examples:
# calculate_tip(50, 20) should return 10.
#
# Write your function and test its output below.

def calculate_tip(bill, tip_percent):
    tip_amount = bill * (tip_percent / 100)
    return tip_amount


print('Exercise 7:', calculate_tip(50, 20))

# Exercise 8: Calculate Product of Numbers
#
# Write a function named `product` that takes an arbitrary number of numbers, multiplies them, and returns the product.
# Review your notes on *args for handling an arbitrary number of arguments.
#
# Examples:
# product(-1, 4) should return -4.
# product(2, 5, 5) should return 50.
#
# Define the function and call it with different sets of numbers to test.

def product(*args):
# *args allows function to accept ANY number of arguments
# args becomes a tuple containing all the numbers passed in
    # Example: product(2, 5, 5) → args = (2, 5, 5)

    result = 1
    # LOOP through each number in args
    for num in args:
        # MULTIPLY result by current number
        result *= num
    return result




print('Exercise 8:', product(2, 5, 5))
print('Exercise 8:', product(2, 69, 100_000_000))# Age of universe in years: approximately 13,800,000,000

# Exercise 9: Basic Calculator
#
# Create a function named `basic_calculator` that takes three arguments: 
# two numbers and a string representing an operation ('add', 'subtract', 'multiply', 'divide'). 
# Perform the provided operation on the two numbers. In operations where the order of numbers is important, 
# treat the first parameter as the first operand and the second parameter as the second operand.
#
# Examples:
# basic_calculator(10, 5, 'subtract') should return 5.
# basic_calculator(10, 5, 'add') should return 15.
# basic_calculator(10, 5, 'multiply') should return 50.
# basic_calculator(10, 5, 'divide') should return 2.
#
# Define the function and then call it below.
def basic_calculator(num1, num2, operation):
    if operation == 'add':
        return num1 + num2

    elif operation == 'subtract':
        return num1 - num2

    elif operation == 'multiply':
        return num1 * num2
    
    elif operation == "divide":
        return num1 / num2


print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))
print('Exercise 9 Result:', basic_calculator(20, 10, "multiply"))
print('Exercise 9 Result:', basic_calculator(60, 30, "divide"))
print('Exercise 9 Result:', basic_calculator(80, 40, "add"))
