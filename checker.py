import subprocess
import sys
import re

tests = [
    {
        "input": "0.52 -3.552 3.24",
        "expected": [1.870927, 1.115212, -2.986184]
    },
    {
        "input": "1 -6 11", 
        "expected": [3.0, 2.0, 1.0]
    }
]

def run_test(input_data, expected_output):
    process = subprocess.run(
        ["./solution"],
        input=input_data,
        text=True,
        capture_output=True
    )
    
    if process.returncode != 0:
        print(f"Ошибка выполнения программы (код {process.returncode})")
        return False
        
    output = process.stdout
    numbers = re.findall(r"=\s*(-?\d+\.\d+)", output)
    
    if len(numbers) != 3:
        print(f"ОШИБКА: Не удалось найти 3 корня в выводе. Вывод программы:\n{output}")
        return False
        
    actual_values = [float(num) for num in numbers]
    
    actual_values.sort()
    expected_sorted = sorted(expected_output)
    
    is_correct = True
    for actual, expected in zip(actual_values, expected_sorted):
        if abs(actual - expected) > 0.01:
            is_correct = False
            break
            
    if not is_correct:
        print(f"ТЕСТ ПРОВАЛЕН!")
        print(f"Вход: {input_data}")
        print(f"Ожидалось: {expected_sorted}")
        print(f"Получено: {actual_values}")
        return False
        
    return True

print("Запуск тестов...")
all_passed = True
for test in tests:
    if not run_test(test["input"], test["expected"]):
        all_passed = False

if not all_passed:
    sys.exit(1)
else:
    print("Все тесты пройдены успешно!")
