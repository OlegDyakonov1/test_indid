import pytest
from api.api_client import ApiClient
from api.auth_api import login, register
from assertions.base_assertions import assert_status_code
from http import HTTPStatus
import time


@pytest.fixture(scope="session")
def client():
    """Один клиент на всю сессию тестов."""
    return ApiClient()


@pytest.fixture(scope="session")
def test_user_credentials():
    """Создаёт уникальные данные тестового пользователя."""
    timestamp = int(time.time())
    return {
        "username": f"autotest_{timestamp}",
        "password": "TestPass123",
        "email": f"autotest_{timestamp}@example.com"
    }


@pytest.fixture(scope="session")
def user_token(client, test_user_credentials):
    """
    Токен обычного пользователя.
    Регистрирует пользователя, если его нет, и возвращает токен.
    """
    username = test_user_credentials["username"]
    password = test_user_credentials["password"]
    email = test_user_credentials["email"]

    print(f"\n🔍 Попытка логина для пользователя: {username}")

    response = login(client, username, password)

    if response.status_code == HTTPStatus.UNAUTHORIZED:
        # Пользователя нет, регистрируем
        print(f"📝 Пользователь не найден, регистрируем: {username}")
        register_response = register(client, username, email, password)

        if register_response.status_code != HTTPStatus.OK:
            print(f"❌ Ошибка регистрации: {register_response.text}")
            pytest.fail(f"Не удалось зарегистрировать пользователя: {register_response.text}")

        print(f"✅ Зарегистрирован пользователь: {username}")

        # Пробуем логиниться снова
        response = login(client, username, password)

    assert_status_code(response, HTTPStatus.OK)

    data = response.json()
    assert "access_token" in data, f"Нет access_token в ответе: {data}"

    print(f"✅ Токен получен для: {username}")
    return data["access_token"]


# ========== НОВЫЕ ФИКСТУРЫ ДЛЯ АДМИНИСТРАТОРА (не ломают существующие тесты) ==========

@pytest.fixture(scope="session")
def admin_credentials():
    """Учётные данные администратора."""
    return {
        "username": "admin",
        "password": "admin123"
    }


@pytest.fixture(scope="session")
def admin_token(client, admin_credentials):
    """Токен администратора."""
    username = admin_credentials["username"]
    password = admin_credentials["password"]

    print(f"\n🔍 Попытка логина для администратора: {username}")

    response = login(client, username, password)

    if response.status_code != HTTPStatus.OK:
        print(f"⚠️ Ошибка: {response.status_code} - {response.text}")
        pytest.skip(f"Не удалось авторизоваться как {username}")

    data = response.json()
    assert "access_token" in data, f"Нет access_token в ответе: {data}"

    print(f"✅ Токен администратора получен!")
    return data["access_token"]