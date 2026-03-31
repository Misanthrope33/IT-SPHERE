import unittest
from main import register, users


class TestRegister(unittest.TestCase):

    def setUp(self):
        users.clear()  # очищаем список перед каждым тестом

    def test_success_registration(self):
        result = register("user1", "123456", "test@mail.com")
        self.assertEqual(result, "Успешная регистрация")

    def test_empty_login(self):
        result = register("", "123456", "test@mail.com")
        self.assertEqual(result, "Ошибка: пустой логин")

    def test_empty_password(self):
        result = register("user1", "", "test@mail.com")
        self.assertEqual(result, "Ошибка: пустой пароль")

    def test_short_password(self):
        result = register("user1", "123", "test@mail.com")
        self.assertEqual(result, "Ошибка: пароль слишком короткий")

    def test_empty_email(self):
        result = register("user1", "123456", "")
        self.assertEqual(result, "Ошибка: пустой email")

    def test_invalid_email(self):
        result = register("user1", "123456", "testmail.com")
        self.assertEqual(result, "Ошибка: некорректный email")

    def test_invalid_login(self):
        result = register("user!@", "123456", "test@mail.com")
        self.assertEqual(result, "Ошибка: недопустимые символы")

    def test_user_exists(self):
        register("user1", "123456", "test@mail.com")
        result = register("user1", "123456", "test@mail.com")
        self.assertEqual(result, "Пользователь уже существует")


if __name__ == "__main__":
    unittest.main()