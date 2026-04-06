def add(x, y):
    """Эта функция складывает два числа."""
    return x + y

def add(x, y):
    """Эта функция складывает два числа."""
    return x + y
def get_user_full_name(user_data):
    """Возвращает полное имя пользователя из словаря."""
    first_name = user_data.get("first_name", "")
    last_name = user_data.get("last_name", "")
    return f"{first_name} {last_name}".strip()

def is_valid_password(password: str) -> bool:
    """
    Проверяет, соответствует ли пароль минимальным требованиям по длине.
    Требования: длина пароля должна быть не менее 8 символов.
    """
    return len(password) >= 8