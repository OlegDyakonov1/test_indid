# API AutoTests for secby.ru

##  Описание проекта

Проект содержит набор автоматизированных тестов для тестирования REST API учебного сервиса заметок (https://secby.ru).

Тесты покрывают следующие функциональные области:
- **Аутентификация и авторизация** (регистрация, вход, проверка токена)
- **Управление профилем пользователя** (получение, создание, валидация)
- **Администрирование** (проверка ролевой модели: admin vs user)


## Покрытие тестами

### 1. Тесты авторизации (`test_auth.py`) — 7 тестов

| ID теста | Название | Описание |
|----------|----------|----------|
| TC-API-01 | `test_register_success` | Успешная регистрация нового пользователя |
| TC-API-02 | `test_login_success` | Успешный вход с валидными данными |
| TC-API-03 | `test_login_wrong_password` | Вход с неверным паролем → 401 |
| TC-API-04 | `test_login_nonexistent_user` | Вход с несуществующим пользователем → 401 |
| TC-API-05 | `test_register_duplicate_user` | Регистрация существующего username → 400 |
| TC-API-06 | `test_verify_valid_token` | Проверка валидного JWT-токена |
| TC-API-07 | `test_verify_invalid_token` | Проверка невалидного токена → 401 |

### 2. Тесты профиля (`test_profile.py`) — 4 теста

| ID теста | Название | Описание |
|----------|----------|----------|
| TC-API-08 | `test_get_my_profile` | Получение своего профиля (GET /api/profiles/me) |
| TC-API-09 | `test_create_profile` | Создание профиля (POST /api/profiles/) |
| TC-API-10 | `test_create_duplicate_profile` | Создание дубликата профиля → ошибка |
| TC-API-11 | `test_get_my_profile_without_token` | Запрос профиля без токена → 401/403 |

### 3. Тесты администрирования (`test_admin.py`) — 5 тестов

| ID теста | Название | Описание |
|----------|----------|----------|
| TC-ADMIN-01 | `test_admin_can_get_own_profile` | Админ получает свой профиль |
| TC-ADMIN-02 | `test_admin_can_get_all_profiles` | Админ получает список всех профилей |
| TC-ADMIN-03 | `test_regular_user_can_list_all_profiles` | Обычный пользователь получает список (доступ разрешён API) |
| TC-ADMIN-04 | `test_admin_can_get_user_by_id` | Админ получает данные любого пользователя по ID |
| TC-ADMIN-05 | `test_regular_user_cannot_get_another_user_by_id` | Обычный пользователь не может получить чужой профиль → 403 |

