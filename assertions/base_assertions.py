from http import HTTPStatus
from pydantic import BaseModel
from typing import Type, Union


def assert_status_code(response, expected_code: Union[HTTPStatus, int]):
    """Проверяет, что код ответа совпадает с ожидаемым."""
    if isinstance(expected_code, HTTPStatus):
        expected_code = expected_code.value

    assert response.status_code == expected_code, \
        f"Ожидался код {expected_code}, но получен {response.status_code}\n" \
        f"URL: {response.request.url}\nТело ответа: {response.text}"


def assert_schema(response, model: Type[BaseModel]):
    """Проверяет, что JSON-ответ соответствует Pydantic-модели."""
    try:
        model.model_validate(response.json())
    except Exception as e:
        print(f"⚠️ Ошибка валидации схемы: {e}")
        print(f"📄 Реальный ответ: {response.text}")
        raise AssertionError(f"Схема ответа не соответствует ожидаемой: {e}")