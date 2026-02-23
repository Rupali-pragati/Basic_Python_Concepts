# factorial.py
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

# Step 2: Call the function with a sample number
num = int(input("Enter a number: "))
print(f"The factorial of {num} is {factorial(num)}")