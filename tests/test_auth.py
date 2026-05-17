import pytest
from api.auth_api import login, register, verify_token
from assertions.base_assertions import assert_status_code, assert_schema
from models.auth_models import RegisterResponse, LoginResponse, VerifyResponse
from http import HTTPStatus


class TestAuth:
    def test_register_success(self, client):
        """TC-API-01: Успешная регистрация нового пользователя."""
        import time
        unique_name = f"testuser_{int(time.time())}"
        unique_email = f"{unique_name}@example.com"

        response = register(client, unique_name, unique_email, "TestPass123")

        assert response.status_code == HTTPStatus.OK
        assert_schema(response, RegisterResponse)

        data = response.json()
        assert data["message"] == "Account registered successfully"
        assert data["account"]["username"] == unique_name
        assert data["account"]["email"] == unique_email
        assert data["account"]["id"] > 0

    def test_login_success(self, client, user_token, test_user_credentials):
        """
        TC-API-02: Успешный вход с валидными данными.
        Использует пользователя, созданного в фикстуре user_token.
        """
        # Используем данные из test_user_credentials (те же, что в user_token)
        response = login(
            client,
            test_user_credentials["username"],
            test_user_credentials["password"]
        )

        assert response.status_code == HTTPStatus.OK
        assert_schema(response, LoginResponse)

        data = response.json()
        assert "access_token" in data
        assert data["access_token"] != ""
        assert data["token_type"] == "bearer"

    def test_login_wrong_password(self, client, test_user_credentials):
        """TC-API-03: Неверный пароль -> 401 Unauthorized."""
        response = login(client, test_user_credentials["username"], "wrongpass")
        assert response.status_code == HTTPStatus.UNAUTHORIZED

    def test_login_nonexistent_user(self, client):
        """TC-API-04: Несуществующий пользователь -> 401."""
        response = login(client, "nonexistent_user_12345", "somepass")
        assert response.status_code == HTTPStatus.UNAUTHORIZED

    def test_register_duplicate_user(self, client, test_user_credentials):
        """TC-API-05: Регистрация с уже существующим username."""
        response = register(
            client,
            test_user_credentials["username"],
            "another_email@example.com",
            "TestPass123"
        )
        assert response.status_code == HTTPStatus.BAD_REQUEST
        assert "already exists" in response.text

    def test_verify_valid_token(self, client, user_token):
        """TC-API-06: Проверка валидного токена."""
        response = verify_token(client, user_token)

        assert response.status_code == HTTPStatus.OK
        assert_schema(response, VerifyResponse)

        data = response.json()
        assert data["message"] == "Token is valid"
        assert data["user"]["username"] is not None
        assert data["user"]["role"]["name"] == "user"

    def test_verify_invalid_token(self, client):
        """TC-API-07: Проверка невалидного токена."""
        response = verify_token(client, "invalid.token.here")
        assert response.status_code == HTTPStatus.UNAUTHORIZED