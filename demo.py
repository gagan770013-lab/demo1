# buggy_program.py

def divide_numbers(a, b):
    # Implementation error: division by zero not handled properly
    return a / b  

def process_list(numbers):
    result = []
    for i in range(len(numbers)):
        # Implementation error: off-by-one mistake (will cause IndexError)
        result.append(numbers[i+1])  
    return result

def main():
    # Hardcoded values (bad practice)
    x = 10
    y = 0  

    # Unused variable
    unused_var = "I am never used"

    try:
        print("Division result:", divide_numbers(x, y))
    except:
        # Bad practice: catching all exceptions without handling
        print("Something went wrong!")  

    nums = [1, 2, 3]
    processed = process_list(nums)
    print("Processed list:", processed)

if __name__ == "__main__":
    main()
