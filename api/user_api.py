def get_my_profile(client, token: str):
    """GET /api/profiles/me - Получить свой профиль."""
    headers = {"Authorization": f"Bearer {token}"}
    return client.get("/api/profiles/me", headers=headers)


def update_my_profile(client, token: str, profile_data: dict):
    """
    PUT /api/profiles/me - Обновить свой профиль.
    Если возвращает 404, возможно нужен другой эндпоинт.
    """
    headers = {"Authorization": f"Bearer {token}"}
    # Пробуем PUT на /api/profiles/me
    response = client.put("/api/profiles/me", headers=headers, json=profile_data)

    if response.status_code == 404:
        # Альтернативный эндпоинт (если есть)
        print(f"⚠️ PUT /api/profiles/me вернул 404, пробуем PATCH...")
        response = client.patch("/api/profiles/me", headers=headers, json=profile_data)

    return response


def create_profile(client, token: str, profile_data: dict):
    """POST /api/profiles/ - Создать профиль."""
    headers = {"Authorization": f"Bearer {token}"}
    return client.post("/api/profiles/", headers=headers, json=profile_data)


def delete_profile(client, token: str):
    """DELETE /api/profiles/me - Удалить профиль (если есть)."""
    headers = {"Authorization": f"Bearer {token}"}
    return client.delete("/api/profiles/me", headers=headers)