# assignment 
# ======================
# FUNCTIONS & SCOPE TASKS
# ======================

# 1
def task1_sum_of_two_numbers(a, b):
    """
    Task 1:
    Write a function that accepts two numbers (a and b) as parameters
    and returns their sum.
    Test the function by calling it with different numbers.
    """
    c = a + b
    print(f"The sum is {c}")
    return c

task1_sum_of_two_numbers(1, 9)
task1_sum_of_two_numbers(4, 6)
task1_sum_of_two_numbers(3, 5)


# 2
def task2_square_number(n):
    """
    Task 2:
    Write a function that accepts a number and returns its square.
    Example: square_number(5) → 25
    """
    c = n ** 2 
    print(f"The square_number of {n}  is {c}")
    return c
task2_square_number(4)
task2_square_number(10)
task2_square_number(5)

# 3
def task3_greet_user(name):
    """
    Task 3:
    Write a function that accepts a person's name as a parameter
    and prints a greeting message like: "Hello, John!"
    """
    c = name
    print(f"Good morning {name}")
    return c
task3_greet_user('Joe')
task3_greet_user('John')

# 4
def task4_area_of_rectangle(length, width):
    """
    Task 4:
    Write a function that accepts the length and width of a rectangle
    and returns its area.
    Formula: area = length * width
    """
    area = length * width
    print(f"The area of rectangle with length {length} and width {width} is {area}")
    return area
task4_area_of_rectangle(4, 5)


# 5
def task5_perimeter_of_square(side):
    """
    Task 5:
    Write a function that accepts the side length of a square
    and returns its perimeter.
    Formula: perimeter = 4 * side
    """
    perimeter = 4 * side
    print(f"Perimter of a square with side {side} is {perimeter}")
    return perimeter
task5_perimeter_of_square(2)


# 6
def task6_celsius_to_fahrenheit(celsius):
    """
    Task 6:
    Write a function that converts a temperature from Celsius to Fahrenheit.
    Formula: (celsius * 9/5) + 32
    """
    fahrenheit = (celsius * 9/5) + 32
    print(f'{celsius} degrees celsius is equal to {fahrenheit} degrees fahrenheit')
    return fahrenheit
task6_celsius_to_fahrenheit(20)

# 7
def task7_find_max(a, b, c):
    """
    Task 7:
    Write a function that accepts three numbers as parameters
    and returns the largest number.
    """
    if a >= b and a >= c:
	    maximum = a
    elif b >= a and b >= c:
	    maximum = b
    else:
	    maximum = c
    
    print(f"The largest number between {a}, {b} and {c} is {maximum}")
    
    return maximum

task7_find_max(2, 3, 90)

# 8
def task8_even_or_odd(n):
    """
    Task 8:
    Write a function that accepts a number and returns
    "Even" if the number is even, and "Odd" if the number is odd.
    """
    if n % 2 == 0:
	    result = 'Even'
    else:
	    result = 'Odd'
    print(f"The entered number {n} is {result}")

    return result

task8_even_or_odd(13)


# 9
def task9_count_vowels(word):
    """
    Task 9:
    Write a function that accepts a word as a parameter
    and returns the number of vowels (a, e, i, o, u) in the word.
    Example: count_vowels("apple") → 2
    """
    vowels = 'aeiouAEIOU'
    count = sum(1 for char in word if char in vowels)
    print(f'The word {word} has {count} vowels')
    return count

task9_count_vowels('mississippi')




# 10
def task10_multiply_list(numbers):
    """
    Task 10:
    Write a function that accepts a list of numbers as a parameter
    and returns the product of all the numbers in the list.
    Example: multiply_list([1, 2, 3, 4]) → 24
    """
    product = 1
    for num in numbers:
        product *= num
    print(f'The product of {numbers} is {product}')
    return product
task10_multiply_list([1, 2, 3, 4])


# 11
def task11_reverse_string(text):
    """
    Task 11:
    Write a function that accepts a string as a parameter
    and returns the string reversed.
    Example: reverse_string("hello") → "olleh"
    """
    reversed_text = text[::-1]
    print(f'The reverse of "{text}" is "{reversed_text}"')
    return reversed_text

task11_reverse_string('january')


# 12
def task12_is_prime(n):
    """
    Task 12:
    Write a function that accepts a number as a parameter
    and returns True if the number is prime, otherwise False.
    """
    if n < 2:
        print(f"{n} is not a prime number")
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print(f"{n} is not a prime number")
            return False
    print(f"{n} is a prime number")
    return True
task12_is_prime(7)
task12_is_prime(10)


# 13
def task13_scope_demo():
    """
    Task 13:
    Demonstrate local and global scope.
    Create a global variable, and then inside a function,
    create a local variable with the same name. Print both
    to show how local and global scope works.
    """
    x = "local variable"

    def inner():
        nonlocal_x = "inner local variable"
        print("Inside inner function:", nonlocal_x)

    print("Outside inner function:", x)
    inner()

task13_scope_demo()


# 14
def task14_sum_list(numbers):
    """
    Task 14:
    Write a function that accepts a list of numbers
    and returns the sum of all the elements in the list.
    Do not use Python's built-in sum() function.
    """
    total = 0
    for num in numbers:
        total += num
    print(f"The sum of {numbers} is {total}")
    return total

task14_sum_list([1, 2, 3, 4])
task14_sum_list([10, 20, 30])


# 15
def task15_average_of_list(numbers):
    """
    Task 15:
    Write a function that accepts a list of numbers
    and returns the average.
    Formula: average = sum of numbers / count of numbers
    """
    if len(numbers) == 0:
        print("The list is empty, cannot calculate average.")
        return None
    
    total = 0
    for num in numbers:
	    total += num
    average = total / len(numbers)
    print(f'The average if {numbers} is {average}')
    return average

task15_average_of_list([1, 2, 3, 4])
task15_average_of_list([10, 20, 30, 40])


# 16
def task16_factorial(n):
    """
    Task 16:
    Write a function that accepts a number and returns its factorial
    using a loop (not recursion).
    Example: factorial(5) → 120
    """
    if n < 0:
        print("Factorial is not defined for negative numbers")
        return None
    
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print(f"The factorial of {n} is {fact}")
    return fact


task16_factorial(6)
task16_factorial(3)


# 17
def task17_palindrome_check(word):
    """
    Task 17:
    Write a function that checks if a word is a palindrome.
    A palindrome reads the same forwards and backwards.
    Example: palindrome_check("madam") → True
    """
    cleaned = word.lower().replace(" ", "")
    is_palindrome = cleaned == cleaned[::-1]
    print(f"'{word}' is a palindrome? {is_palindrome}")
    return is_palindrome


task17_palindrome_check("madam")
task17_palindrome_check("hello")


# 18
def task18_convert_minutes_to_hours(minutes):
    """
    Task 18:
    Write a function that accepts minutes as input
    and converts it into hours and minutes.
    Example: 130 minutes → "2 hour(s) 10 minute(s)"
    """
    if minutes < 0:
        print("Minutes cannot be negative.")
        return None

    hours = minutes // 60
    remaining_minutes = minutes % 60
    result = f"{hours} hour(s) {remaining_minutes} minute(s)"
    print(f"{minutes} minutes = {result}")
    return result

task18_convert_minutes_to_hours(130)
task18_convert_minutes_to_hours(45)

# 19
def task19_find_min(numbers):
    """
    Task 19:
    Write a function that accepts a list of numbers
    and returns the smallest number.
    Do not use Python's built-in min() function.
    """
    if len(numbers) == 0:
        print("The list is empty, cannot find minimum.")
        return None

    smallest = numbers[0]
    for num in numbers[1:]:
        if num < smallest:
            smallest = num
    print(f"The smallest number in {numbers} is {smallest}")
    return smallest

task19_find_min([5, 2, 9, 1, 7])
task19_find_min([10])



# 20
def task20_simple_interest(principal, rate, time):
    """
    Task 20:
    Write a function that calculates simple interest.
    Formula: (principal * rate * time) / 100
    """
    si = (principal * rate * time) / 100
    print(f"Simple interest for P={principal}, R={rate}, T={time} is {si}")
    return si

task20_simple_interest(1000, 5, 2)
task20_simple_interest(1500, 7.5, 3)


# 21
def task21_calculator(a, b, operation):
    """
    Task 21:
    Write a function that works like a simple calculator.
    It should accept two numbers and an operation (+, -, *, /)
    and return the result.
    Example: calculator(4, 2, "+") → 6
    """
    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    elif operation == "*":
        result = a * b
    elif operation == "/":
        if b == 0:
            print("Error: Division by zero is not allowed.")
            return None
        result = a / b
    else:
        print(f"Invalid operation '{operation}'")
        return None

    print(f"{a} {operation} {b} = {result}")
    return result

task21_calculator(4, 2, "+")
task21_calculator(10, 5, "-")
task21_calculator(3, 7, "*")
task21_calculator(20, 4, "/")
task21_calculator(5, 0, "/")


# 22
def task22_string_length(text):
    """
    Task 22:
    Write a function that accepts a string
    and returns its length without using len().
    """
    count = 0
    for _ in text:
        count += 1
    print(f"The length of '{text}' is {count}")
    return count

task22_string_length("hello")
task22_string_length("python assignment")



# 23
def task23_grade_student(score):
    """
    Task 23:
    Write a function that accepts a score (0–100)
    and returns the grade based on this scale:
    A: 70–100
    B: 60–69
    C: 50–59
    D: 40–49
    E: 30–39
    F: 0–29
    """
    if score < 0 or score > 100:
        print("Invalid score. Must be between 0 and 100.")
        return None

    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 40:
        grade = "D"
    elif score >= 30:
        grade = "E"
    else:
        grade = "F"

task23_grade_student(85)
task23_grade_student(45)
task23_grade_student(20)


# 24
def task24_swap_values(a, b):
    """
    Task 24:
    Write a function that accepts two values
    and returns them swapped.
    Example: swap_values(3, 7) → (7, 3)
    """
    print(f"Before swap: a={a}, b={b}")
    a, b = b, a
    print(f"After swap: a={a}, b={b}")
    return a, b

task24_swap_values(3, 7)
task24_swap_values("hello", "world")


# 25
counter = 0

def task25_scope_counter():
    """
    Task 25:
    Create a counter function that uses a global variable.
    Each time the function is called, it should increase
    the counter by 1 and print the current count.
    This demonstrates modifying global variables inside functions.
    """
    global counter
    counter += 1
    print(f"Counter is now: {counter}")
    return counter

task25_scope_counter()
task25_scope_counter()
task25_scope_counter()
task25_scope_counter()




# ================================
# ADDITIONAL 25 FUNCTION TASKS
# ================================

# 26
def task26_calculate_bmi(weight, height):
    """
    Task 26:
    Write a function that accepts weight (kg) and height (m),
    and returns the Body Mass Index (BMI).
    Formula: BMI = weight / (height^2)
    Round the result to 2 decimal places.
    """
    if height <= 0:
        print("Height must be greater than 0.")
        return None

    bmi = weight / (height ** 2)
    bmi = round(bmi, 2)
    print(f"BMI for weight={weight}kg and height={height}m is {bmi}")
    return bmi

task26_calculate_bmi(70, 1.75)
task26_calculate_bmi(90, 1.8)



# 27
def task27_discounted_price(price, discount_percent):
    """
    Task 27:
    Write a function that accepts an item's price and discount percentage,
    and returns the final price after discount.
    Example: discounted_price(1000, 20) → 800
    """
    if discount_percent < 0 or discount_percent > 100:
        print("Discount percent must be between 0 and 100.")
        return None

    discount = (price * discount_percent) / 100
    final_price = price - discount
    print(f"Original price: {price}, Discount: {discount_percent}%, Final price: {final_price}")
    return final_price


task27_discounted_price(1000, 20)
task27_discounted_price(500, 50)



# 28
def task28_movie_ticket_price(age):
    """
    Task 28:
    Write a function that determines ticket price based on age:
    - Age < 12: 500
    - 12 <= Age < 18: 700
    - 18 <= Age < 60: 1000
    - Age >= 60: 600
    Return the ticket price.
    """
    if age < 0:
        print("Invalid age.")
        return None

    if age < 12:
        price = 500
    elif age < 18:
        price = 700
    elif age < 60:
        price = 1000
    else:
        price = 600

    print(f"Ticket price for age {age} is {price}")
    return price

task28_movie_ticket_price(10)
task28_movie_ticket_price(15)
task28_movie_ticket_price(25)
task28_movie_ticket_price(65)


# 29
def task29_shopping_total(prices):
    """
    Task 29:
    Write a function that accepts a list of item prices
    and returns the total cost of all items.
    """
    total = 0
    for p in prices:
        total += p
    print(f"Total shopping cost for {prices} is {total}")
    return total


task29_shopping_total([100, 200, 300])
task29_shopping_total([50, 75, 25, 150])


# 30
def task30_convert_to_seconds(hours, minutes, seconds):
    """
    Task 30:
    Write a function that accepts hours, minutes, and seconds
    and converts the entire time to total seconds.
    Example: 1h 1m 1s → 3661 seconds
    """
    total_seconds = (hours * 3600) + (minutes * 60) + seconds
    print(f"{hours}h {minutes}m {seconds}s = {total_seconds} seconds")
    return total_seconds

task30_convert_to_seconds(1, 1, 1)
task30_convert_to_seconds(2, 30, 15)

# 31
def task31_find_median(numbers):
    """
    Task 31:
    Write a function that accepts a list of numbers
    and returns the median value.
    (Hint: Sort the list first, then handle odd/even length cases.)
    """
    if len(numbers) == 0:
        print("Empty list has no median.")
        return None

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2

    if n % 2 == 1:  # odd length
        median = sorted_numbers[mid]
    else:  # even length
        median = (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2

    print(f"The median of {numbers} is {median}")
    return median


task31_find_median([3, 1, 2])
task31_find_median([4, 1, 2, 3])


# 32
def task32_parking_fee(hours):
    """
    Task 32:
    Write a function that calculates parking fees:
    - First 2 hours: 200 Naira flat
    - Every additional hour: 100 Naira
    Example: parking_fee(5) → 200 + 3*100 = 500
    """
    if hours <= 0:
        print("Invalid hours. Must be positive.")
        return None

    if hours <= 2:
        fee = 200
    else:
        fee = 200 + (hours - 2) * 100

    print(f"Parking fee for {hours} hour(s) is {fee} Naira")
    return fee

task32_parking_fee(2)
task32_parking_fee(5)



# 33
def task33_word_count(sentence):
    """
    Task 33:
    Write a function that accepts a sentence
    and returns the number of words in it.
    Example: "I love Python" → 3
    """
    words = sentence.split()
    count = 0
    for _ in words:
        count += 1
    print(f"The sentence '{sentence}' has {count} words")
    return count

task33_word_count("I love Python")
task33_word_count("This is a longer test sentence")


# 34
def task34_capitalize_names(names):
    """
    Task 34:
    Write a function that accepts a list of names in lowercase
    and returns a new list with each name capitalized.
    Example: ["john", "mary"] → ["John", "Mary"]
    """
    capitalized = [name.capitalize() for name in names]
    print(f"Capitalized names: {capitalized}")
    return capitalized

task34_capitalize_names(["john", "mary", "peter"])



# 35
def task35_student_pass_fail(score):
    """
    Task 35:
    Write a function that accepts a student's score
    and returns "Pass" if score >= 50, otherwise "Fail".
    """

    result = "Pass" if score >= 50 else "Fail"
    print(f"Score {score}: {result}")
    return result

task35_student_pass_fail(75)
task35_student_pass_fail(45)



# 36
def task36_calculate_fine(days_late):
    """
    Task 36:
    Write a function that calculates library book fine:
    - First 5 days: 20 per day
    - 6–10 days: 50 per day
    - Beyond 10 days: 100 per day
    Example: calculate_fine(7) → 5*20 + 2*50 = 200
    """

    if days_late <= 0:
        print("No fine, book returned on time.")
        return 0

    fine = 0
    if days_late <= 5:
        fine = days_late * 20
    elif days_late <= 10:
        fine = (5 * 20) + (days_late - 5) * 50
    else:
        fine = (5 * 20) + (5 * 50) + (days_late - 10) * 100

    print(f"Fine for {days_late} day(s) late is {fine}")
    return fine

task36_calculate_fine(3)
task36_calculate_fine(7)
task36_calculate_fine(12)



# 37
def task37_convert_currency(amount, rate):
    """
    Task 37:
    Write a function that converts money from one currency to another
    using a given conversion rate.
    Example: convert_currency(100, 1500) → 150000
    """
    converted = amount * rate
    print(f"{amount} at rate {rate} = {converted}")
    return converted

task37_convert_currency(100, 1500)
task37_convert_currency(250, 750)




# 38
def task38_gas_station_bill(liters, price_per_liter):
    """
    Task 38:
    Write a function that accepts the number of liters purchased
    and the price per liter, then returns the total cost.
    """
    total_cost = liters * price_per_liter
    print(f"Bill for {liters} liters at {price_per_liter}/liter = {total_cost}")
    return total_cost

task38_gas_station_bill(20, 650)
task38_gas_station_bill(35.5, 700)


# 39
def task39_is_leap_year(year):
    """
    Task 39:
    Write a function that accepts a year and returns True if it is a leap year,
    otherwise False.
    Rule: Year divisible by 4 → leap year, but divisible by 100 → not leap,
    unless divisible by 400.
    """
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year} is a leap year")
        return True
    else:
        print(f"{year} is not a leap year")
        return False

task39_is_leap_year(2024)
task39_is_leap_year(1900)
task39_is_leap_year(2000)


# 40
def task40_password_strength(password):
    """
    Task 40:
    Write a function that checks password strength:
    - Length >= 8
    - Contains at least one digit
    - Contains at least one uppercase letter
    Return "Strong" if all conditions are met, otherwise "Weak".
    """
    has_digit = any(ch.isdigit() for ch in password)
    has_upper = any(ch.isupper() for ch in password)
    long_enough = len(password) >= 8

    if has_digit and has_upper and long_enough:
        strength = "Strong"
    else:
        strength = "Weak"

    print(f"Password '{password}' is {strength}")
    return strength

task40_password_strength("Password123")
task40_password_strength("weakpass")


# 41
def task41_shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1):
    """
    Task 41:
    Write a function to calculate the total price of a shirt order.
    - If quantity >= discount_threshold, apply discount_rate.
    Example: shirt_order(12, 2000) → discounted price
    """
    total_price = quantity * price_per_shirt
    if quantity >= discount_threshold:
        discount = total_price * discount_rate
        total_price -= discount
        print(f"Applied {discount_rate*100}% discount for {quantity} shirts.")
    print(f"Total price for {quantity} shirts is {total_price}")
    return total_price

task41_shirt_order(5, 2000)
task41_shirt_order(12, 2000)



# 42
def task42_find_mode(numbers):
    """
    Task 42:
    Write a function that finds the mode (most frequent number) in a list.
    If there are multiple modes, return any one of them.
    """
    if not numbers:
        print("Empty list has no mode.")
        return None

    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1

    mode = max(frequency, key=frequency.get)
    print(f"The mode of {numbers} is {mode}")
    return mode

task42_find_mode([1, 2, 2, 3, 4])
task42_find_mode([5, 5, 6, 6, 7])


# 43
def task43_student_average(scores):
    """
    Task 43:
    Write a function that accepts a dictionary of subject:score
    and returns the student's average score.
    Example: {"math": 80, "english": 70} → 75.0
    """
    if not scores:
        print("No scores provided.")
        return None

    total = 0
    count = 0
    for subject, score in scores.items():
        total += score
        count += 1

    average = total / count
    print(f"Average score from {scores} is {average}")
    return average

task43_student_average({"math": 80, "english": 70})
task43_student_average({"math": 90, "english": 85, "science": 95})


# 44
def task44_calculate_age(current_year, birth_year):
    """
    Task 44:
    Write a function that accepts current year and birth year,
    and returns the age.
    Example: calculate_age(2025, 2000) → 25
    """
    if current_year < birth_year:
        print("Invalid years provided.")
        return None

    age = current_year - birth_year
    print(f"Age in {current_year} for birth year {birth_year} is {age}")
    return age

task44_calculate_age(2025, 2000)
task44_calculate_age(2025, 2026)



# 45
def task45_salary_after_tax(salary, tax_rate=0.15):
    """
    Task 45:
    Write a function that calculates net salary after deducting tax.
    Example: salary_after_tax(100000) → 85000
    """
    if salary < 0:
        print("Salary cannot be negative.")
        return None

    net_salary = salary * (1 - tax_rate)
    print(f"Net salary after {tax_rate*100}% tax on {salary} is {net_salary}")
    return net_salary

task45_salary_after_tax(100000)
task45_salary_after_tax(50000, 0.2)



# 46
def task46_water_bill(units):
    """
    Task 46:
    Write a function to calculate water bill based on units:
    - First 30 units → 50 per unit
    - Next 20 units → 75 per unit
    - Beyond 50 units → 100 per unit
    """

    if units < 0:
        print("Units cannot be negative.")
        return None

    bill = 0
    if units <= 30:
        bill = units * 50
    elif units <= 50:
        bill = (30 * 50) + (units - 30) * 75
    else:
        bill = (30 * 50) + (20 * 75) + (units - 50) * 100

    print(f"Water bill for {units} units is {bill}")
    return bill

task46_water_bill(25)
task46_water_bill(40)
task46_water_bill(70)


# 47
def task47_find_longest_word(sentence):
    """
    Task 47:
    Write a function that accepts a sentence
    and returns the longest word in it.
    Example: "I love programming" → "programming"
    """
    words = sentence.split()
    if not words:
        print("Empty sentence, no longest word.")
        return None

    longest = words[0]
    for word in words[1:]:
        if len(word) > len(longest):
            longest = word

    print(f"The longest word in '{sentence}' is '{longest}'")
    return longest

task47_find_longest_word("I really need to be an AI developer")
task47_find_longest_word("Blockfuse Labs")



# 48
def task48_banking_withdraw(balance, withdraw_amount):
    """
    Task 48:
    Write a function to simulate ATM withdrawal.
    - If withdraw_amount <= balance, return new balance
    - Otherwise return "Insufficient funds"
    """
    if withdraw_amount <= 0:
        print("Withdrawal amount must be positive.")
        return balance

    if withdraw_amount <= balance:
        new_balance = balance - withdraw_amount
        print(f"Withdrawal successful. New balance: {new_balance}")
        return new_balance
    else:
        print("Insufficient funds")
        return "Insufficient funds"


task48_banking_withdraw(5000, 2000)
task48_banking_withdraw(3000, 4000)


# 49
def task49_calculate_grade_point(score):
    """
    Task 49:
    Write a function that converts score (0–100) into grade points:
    - 70–100 → 5
    - 60–69 → 4
    - 50–59 → 3
    - 45–49 → 2
    - 40–44 → 1
    - <40 → 0
    """
    if score < 0 or score > 100:
        print("Invalid score. Must be between 0 and 100.")
        return None

    if score >= 70:
        gp = 5
    elif score >= 60:
        gp = 4
    elif score >= 50:
        gp = 3
    elif score >= 45:
        gp = 2
    elif score >= 40:
        gp = 1
    else:
        gp = 0

    print(f"Score {score} → Grade Point {gp}")
    return gp

task49_calculate_grade_point(85)
task49_calculate_grade_point(62)
task49_calculate_grade_point(47)
task49_calculate_grade_point(30)


# 50
def task50_weather_advice(temperature, raining):
    """
    Task 50:
    Write a function that gives advice based on weather:
    - If raining → "Take an umbrella"
    - Else if temperature > 30 → "Wear light clothes"
    - Else if temperature < 15 → "Wear a jacket"
    - Else → "Weather is fine"
    """
    if raining:
        advice = "Take an umbrella"
    elif temperature > 30:
        advice = "Wear light clothes"
    elif temperature < 15:
        advice = "Wear a jacket"
    else:
        advice = "Weather is fine"

    print(f"Temperature: {temperature}, Raining: {raining} → {advice}")
    return advice


task50_weather_advice(32, False)
task50_weather_advice(10, False)
task50_weather_advice(25, True)
task50_weather_advice(22, False)


