import pytest
from functions import add, get_user_full_name, is_valid_password

def test_add():
    """
    Проверяем, что функция add() правильно складывает два числа.
    """
# Используем assert, чтобы проверить результат
assert add(2, 3) == 5
assert add(-1, 1) == 0
assert add(10, -5) == 5

# ШАГ 1: Создаем фикстуру
@pytest.fixture
def sample_user_data():
    """Фикстура, которая возвращает словарь с данными пользователя."""
    return {
    "first_name": "Jane",
    "last_name": "Doe",
    "email": "jane.doe@example.com"
    }
# ШАГ 2: Используем фикстуру в тестах
def test_get_user_full_name_with_fixture(sample_user_data):
# Pytest автоматически вызовет фикстуру и передаст ее результат
# в аргумент sample_user_data
    assert get_user_full_name(sample_user_data) == "Jane Doe"
def test_user_has_email_with_fixture(sample_user_data):
    assert "email" in sample_user_data

    # Создаем список тестовых сценариев
# Каждый кортеж - это один набор данных: (аргумент_1, аргумент_2, ожидаемый_результат)
test_cases = [
(1, 2, 3), # Обычное сложение
(-1, -1, -2), # Сложение отрицательных чисел
(5, 0, 5), # Сложение с нулем
(-1, 1, 0), # Противоположные числа
(3.5, 2.5, 6.0) # Сложение чисел с плавающей точкой
]
@pytest.mark.parametrize("a, b, expected", test_cases)
def test_add_parametrized(a, b, expected):
    """Проверяем функцию add() с разными наборами данных."""
    assert add(a, b) == expected

def divide(a, b):
    """Делит число a на b."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b

from functions import divide
def test_divide_by_zero_raises_error():
    """Проверяем, что деление на ноль вызывает ValueError."""
with pytest.raises(ValueError):
    divide(10, 0)

@pytest.mark.skip(reason="Эта функция еще в разработке")
def test_new_feature():
# Код теста для новой, еще не готовой функции
    assert False

@pytest.mark.xfail(reason="Известный баг с точностью float, тикет #123")
def test_float_precision_bug():
    assert (0.1 + 0.2) == 0.3 # Этот тест упадет из-за особенностей float

# #@pytest.mark.math // тесты только с math
# def test_add_parametrized(a, b, expected):
# # ...
# @pytest.mark.user_profile тесты только с профилями
# def test_get_user_full_name_with_fixture(sample_user_data):
# # ...

def test_is_valid_password():
    """
     Длина пароля должна быть не менее 8 символов.
    """
# Используем assert, чтобы проверить результат
assert add("1234567890") == True
assert add("12345678") == True
assert add("12345") == False