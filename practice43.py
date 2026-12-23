def divide_numbers(a, b):
    try:
        result = a / b
        print("Result calculated:", result)
        return result
    except ZeroDivisionError:
        print("Zero se divide nahi ho sakta.")
        return None
divide_numbers(10,0)