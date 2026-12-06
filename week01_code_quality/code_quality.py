print('Week 1 - Code Quality Lab')

# Task 2: Understanding Poor Code

# Question 1: Can you easily identify logic blocks?
# Ans: Not really. Everything is squeezed in with one space so I can't
# tell where the loop ends.

# Question 2: Are variable names meaningful?
# Ans: No. a, b, c and x don't say what they hold.

# Question 3: Would this code be easy to debug?
# Ans: No, there are no comments and the if and print sit on one line.


# Task 3: Reformatting Code
# Task 4: Comments & Docstrings
def calculate_total(numbers, show_result):
    """
    Adds the numbers bigger than 10 and takes away 1 for the others.
    """
    total = 0
    for number in numbers:
        if number > 10:
            total = total + number
        else:
            total = total - 1
    # only print when the user asks for it
    if show_result:
        print("Result is:", total)
    return total


data = [1, 5, 12, 20, 3]
result = calculate_total(data, True)
print(result)

# Reflection
# - What is one thing you learned about code quality today?
# Renaming the variables helped the most, I could read it straight away.
# - Why might poor code affect data analysis results?
# In messy code a mistake can hide and then the numbers come out wrong.
