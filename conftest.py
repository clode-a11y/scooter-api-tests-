import pytest

# Базовый URL API
BASE_URL = "https://0e444b0f-1637-4c70-a11a-bf099cc84fd8.serverhub.praktikum-services.ru"

@pytest.fixture
def base_url():
    """Фикстура с базовым URL API"""
    return BASE_URL
