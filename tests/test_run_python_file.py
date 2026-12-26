from functions.run_python_file import run_python_file

result_1 = run_python_file("calculator", "main.py")

result_2 = run_python_file("calculator", "main.py", ["3 + 5"])

result_3 = run_python_file("calculator", "tests.py")

result_4 = run_python_file("calculator", "../main.py")

result_5 = run_python_file("calculator", "nonexistent.py")

result_6 = run_python_file("calculator", "lorem.txt")

print(f"Running test 1: {result_1}")
print(f"Running test 2: {result_2}")
print(f"Running test 3: {result_3}")
print(f"Running test 4: {result_4}")
print(f"Running test 5: {result_5}")
print(f"Running test 6: {result_6}")
