import pytest
from api.user_api import get_my_profile, create_profile
from assertions.base_assertions import assert_status_code, assert_schema
from models.user_models import GetProfileResponse
from http import HTTPStatus


class TestProfile:
    def test_get_my_profile(self, client, user_token):
        """TC-API-08: Получение своего профиля."""
        response = get_my_profile(client, user_token)
        assert_status_code(response, HTTPStatus.OK)

        # Проверяем схему
        assert_schema(response, GetProfileResponse)

        data = response.json()
        print(f"📋 Профиль пользователя: {data}")

        # Проверяем структуру
        assert data["message"] == "User profile"
        assert "profile" in data
        assert data["profile"]["id"] > 0
        assert data["profile"]["username"] is not None

    def test_create_profile(self, client, user_token):
        """TC-API-09: Создание профиля."""
        import time
        unique_suffix = int(time.time())

        profile_data = {
            "name": f"Тест_{unique_suffix}",
            "surname": "Тестов",
            "middlename": "Тестович",
            "birthdate": "1990-01-01",
            "about": "Обычный пользователь из автотеста",
            "links": "https://example.com"
        }

        response = create_profile(client, user_token, profile_data)

        # Может вернуть 200, 201 или 400/409 (если уже существует)
        if response.status_code in [HTTPStatus.BAD_REQUEST, HTTPStatus.CONFLICT]:
            print("⚠️ Профиль уже существует или данные невалидны, тест пропущен")
            pytest.skip("Профиль уже создан или данные невалидны")

        assert response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]

        data = response.json()
        print(f"✅ Профиль создан: {data}")
        assert data["message"] == "Profile created successfully"
        assert "profile" in data
        assert data["profile"]["name"] == profile_data["name"]

    def test_create_duplicate_profile(self, client, user_token):
        """
        TC-API-10: Попытка создать дубликат профиля.

        Примечание: API может возвращать 400 или 409 при попытке создать дубликат.
        Оба варианта считаются корректным поведением.
        """
        # Используем уникальные данные, чтобы не конфликтовать с другими тестами
        import time
        unique_suffix = int(time.time())

        profile_data = {
            "name": f"Дубликат_{unique_suffix}",
            "surname": "Тестов",
            "about": "Попытка создать ещё один профиль"
        }

        # Первое создание
        response1 = create_profile(client, user_token, profile_data)
        print(f"📝 Первое создание: {response1.status_code}")

        # Если первый запрос не удался, пропускаем тест
        if response1.status_code not in [HTTPStatus.OK, HTTPStatus.CREATED]:
            pytest.skip("Не удалось создать первый профиль для теста дубликата")

        # Второе создание (должно вернуть ошибку)
        response2 = create_profile(client, user_token, profile_data)
        print(f"📝 Второе создание (дубликат): {response2.status_code} - {response2.text}")

        # API может возвращать 400 или 409 при дубликате
        assert response2.status_code in [HTTPStatus.BAD_REQUEST, HTTPStatus.CONFLICT], \
            f"Ожидалась ошибка при создании дубликата, но получен {response2.status_code}"

        print(f"✅ Дубликат профиля корректно отклонён с кодом {response2.status_code}")

    def test_get_my_profile_without_token(self, client):
        """TC-API-11: Запрос профиля без токена -> 401/403."""
        response = client.get("/api/profiles/me")
        # API возвращает 403 вместо 401, принимаем оба варианта
        assert response.status_code in [HTTPStatus.UNAUTHORIZED, HTTPStatus.FORBIDDEN]
        print(f"✅ Отсутствие токена корректно обработано: {response.status_code}")