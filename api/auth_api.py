def login(client, username: str, password: str):
    """Отправляет POST-запрос на /api/auth/login и возвращает Response."""
    payload = {"username": username, "password": password}
    return client.post("/api/auth/login", json=payload)

def register(client, username: str, email: str, password: str):
    """Регистрация нового пользователя."""
    payload = {
        "username": username,
        "email": email,
        "password": password
    }
    return client.post("/api/auth/register", json=payload)

def verify_token(client, token: str):
    """Проверка валидности токена."""
    headers = {"Authorization": f"Bearer {token}"}
    return client.post("/api/auth/verify", headers=headers)