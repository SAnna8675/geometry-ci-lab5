import math
import sys
from geometry import area, perimeter

def test_area():
    """Тест для функции площади круга"""
    # Тест 1: Проверка примера из документации
    result = area(3)
    expected = 28.274333882308138
    assert math.isclose(result, expected, rel_tol=1e-10), \
        f"Площадь при r=3: ожидалось {expected}, получено {result}"
    
    # Тест 2: Нулевой радиус
    assert area(0) == 0, "Площадь при r=0 должна быть 0"
    
    # Тест 3: Радиус 1
    assert math.isclose(area(1), math.pi, rel_tol=1e-10), \
        "Площадь при r=1 должна быть π"
    
    print("Все тесты площади пройдены")

def test_perimeter():
    """Тест для функции периметра круга"""
    # Тест 1: Проверка примера из документации
    result = perimeter(1)
    expected = 2 * math.pi
    assert math.isclose(result, expected, rel_tol=1e-10), \
        f"Периметр при r=1: ожидалось {expected}, получено {result}"
    
    # Тест 2: Нулевой радиус
    assert perimeter(0) == 0, "Периметр при r=0 должен быть 0"
    
    # Тест 3: Радиус 2
    assert math.isclose(perimeter(2), 4 * math.pi, rel_tol=1e-10), \
        "Периметр при r=2 должен быть 4π"
    
    print("Все тесты периметра пройдены")

def test_negative_radius():
    """Тест для отрицательного радиуса"""
    # Для площади: (-r)² = r²
    assert area(-5) == area(5), "Площадь для -r и r должна быть одинаковой"
    
    # Для периметра: отрицательный даст отрицательный результат
    assert perimeter(-3) == -perimeter(3), "Периметр для -r должен быть отрицательным"
    
    print("Тесты с отрицательным радиусом пройдены")

def run_all_tests():
    """Запуск всех тестов"""
    print("=" * 60)
    print("ЗАПУСК ЮНИТ-ТЕСТОВ ДЛЯ ГЕОМЕТРИЧЕСКИХ ФУНКЦИЙ")
    print("=" * 60)
    
    tests_passed = 0
    tests_failed = 0
    
    # Список всех тестовых функций
    test_functions = [test_area, test_perimeter, test_negative_radius]
    
    for test_func in test_functions:
        try:
            test_func()
            tests_passed += 1
        except AssertionError as e:
            tests_failed += 1
            print(f"Ошибка в {test_func.__name__}: {e}")
        except Exception as e:
            tests_failed += 1
            print(f"Неожиданная ошибка в {test_func.__name__}: {e}")
    
    print("=" * 60)
    print(f"ИТОГО: {tests_passed} тестов пройдено, {tests_failed} тестов провалено")
    
    if tests_failed == 0:
        print("ВСЕ ТЕСТЫ УСПЕШНО ПРОЙДЕНЫ!")
    else:
        print("НЕКОТОРЫЕ ТЕСТЫ НЕ ПРОЙДЕНЫ")
    
    print("=" * 60)
    
    return tests_failed == 0

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
