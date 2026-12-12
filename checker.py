import subprocess
import sys
import re

tests = [
    {
        "input": "2 3\n",
        "expected": [6.0, 10.0]
    },
    {
        "input": "4.5 2\n",
        "expected": [9.0, 13.0]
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
    numbers = re.findall(r"-?\d+\.\d+|-?\d+", output)
    
    if len(numbers) < 2:
        print(f"ОШИБКА: Не удалось найти ответы в выводе. Вывод программы:\n{output}")
        return False
        
    actual_values = [float(num) for num in numbers[:2]]
    
    is_correct = True
    for actual, expected in zip(actual_values, expected_output):
        if abs(actual - expected) > 0.01:
            is_correct = False
            break
            
    if not is_correct:
        print(f"ТЕСТ ПРОВАЛЕН!")
        print(f"Вход: {input_data}")
        print(f"Ожидалось: {expected_output}")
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
