import pytest

@pytest.fixture(autouse=True)
def send_analitics_data():
    print("[AUTOUSE] Отправляем данные в сервис аналитики")

@pytest.fixture(scope="session")
def settings():
    print("[SESSION] Инициализируем настройки автотестов")

@pytest.fixture(scope="class")
def user():
    print("[CLASS] Создаем данные пользователя один раз на тестовый класс")

@pytest.fixture
def users_client(settings):
    print("[FUNCTION] Создаем API клиент на каждый автотест")

class TestUserFlow:
    def test_user_can_login(self, settings, user, users_client):
        assert 1 == 1

    def test_user_can_create_course(self, settings, user, users_client):
        assert 1 == 1

class TestAccountFlow:
    def test_user_account(self, settings, user, users_client):
        assert 1 == 1

@pytest.fixture(scope="function")
def user_data():
    print("Создаем пользователя до теста (setup)")
    yield {"username": "testuser", "email": "test@example.com"}
    print("Удаляем пользователя после теста (teardown)")

def test_user_email(user_data: dict):
    print(user_data)
    assert user_data["email"] == "test@example.com"

def test_username(user_data: dict):
    print(user_data)
    assert user_data["username"] == "testuser"