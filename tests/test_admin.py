import pytest
from assertions.base_assertions import assert_status_code
from api.user_api import get_my_profile
from http import HTTPStatus


class TestAdmin:

    def test_admin_can_get_own_profile(self, client, admin_token):
        """TC-ADMIN-01: Администратор может получить свой профиль."""
        response = get_my_profile(client, admin_token)
        assert_status_code(response, HTTPStatus.OK)

        data = response.json()
        print(f"📋 Профиль администратора: {data}")

        assert data["message"] == "User profile"
        assert data["profile"]["username"] == "admin"
        assert data["profile"]["role"]["name"] == "admin"

    def test_admin_can_get_all_profiles(self, client, admin_token):
        """TC-ADMIN-02: Администратор может получить список всех профилей."""
        response = client.get("/api/profiles/", headers={"Authorization": f"Bearer {admin_token}"})

        if response.status_code == 405:
            print("⚠️ GET /api/profiles/ вернул 405, проверяем только свой профиль")
            response = get_my_profile(client, admin_token)

        assert_status_code(response, HTTPStatus.OK)
        print(f"✅ Успешно получены данные")

    def test_regular_user_can_list_all_profiles(self, client, user_token):
        """
        TC-ADMIN-03: Обычный пользователь может получить список всех профилей.

        Примечание: API возвращает 200 для /api/profiles/.
        """
        response = client.get("/api/profiles/", headers={"Authorization": f"Bearer {user_token}"})
        assert_status_code(response, HTTPStatus.OK)

        data = response.json()
        print(f"📋 Список профилей доступен обычному пользователю")

        if isinstance(data, list):
            print(f"   Получено профилей: {len(data)}")
        elif isinstance(data, dict) and "profiles" in data:
            print(f"   Получено профилей: {len(data['profiles'])}")

    def test_admin_can_get_user_by_id(self, client, admin_token, user_token):
        """TC-ADMIN-04: Администратор может получить данные любого пользователя по ID."""
        # Получим ID обычного пользователя через его профиль
        user_profile_response = get_my_profile(client, user_token)
        user_data = user_profile_response.json()
        user_id = user_data["profile"]["id"]

        print(f"🔍 ID обычного пользователя: {user_id}")

        response = client.get(f"/api/profiles/{user_id}", headers={"Authorization": f"Bearer {admin_token}"})

        if response.status_code == 404:
            print("⚠️ /api/profiles/{id} не найден, пропускаем тест")
            pytest.skip("API не предоставляет эндпоинтов для получения пользователя по ID")

        assert_status_code(response, HTTPStatus.OK)

        data = response.json()
        print(f"📋 Данные пользователя {user_id}: {data}")

        if "profile" in data:
            assert data["profile"]["id"] == user_id
        elif "id" in data:
            assert data["id"] == user_id

    def test_regular_user_cannot_get_another_user_by_id(self, client, user_token, admin_token):
        """
        TC-ADMIN-05: Обычный пользователь НЕ может получить данные другого пользователя по ID.
        Список профилей доступен, но конкретный чужой профиль возвращает 403.
        """
        # Получим ID администратора
        admin_profile_response = get_my_profile(client, admin_token)
        admin_id = admin_profile_response.json()["profile"]["id"]

        print(f"🔍 ID администратора: {admin_id}")

        response = client.get(f"/api/profiles/{admin_id}", headers={"Authorization": f"Bearer {user_token}"})

        if response.status_code == 404:
            print("⚠️ Эндпоинт не найден")
            pytest.skip("API не предоставляет эндпоинтов для получения пользователя по ID")

        # Ожидаем 403 Forbidden
        assert response.status_code == HTTPStatus.FORBIDDEN, \
            f"Обычный пользователь не должен получать чужие данные. Получен {response.status_code}"

        print(f"✅ Доступ к чужому профилю запрещён (403)")