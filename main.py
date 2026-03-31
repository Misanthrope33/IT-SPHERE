users = []


def register(login, password, email):
    if not login:
        return "Ошибка: пустой логин"

    if not password:
        return "Ошибка: пустой пароль"

    if len(password) < 6:
        return "Ошибка: пароль слишком короткий"

    if not email:
        return "Ошибка: пустой email"

    if "@" not in email:
        return "Ошибка: некорректный email"

    if not login.isalnum():
        return "Ошибка: недопустимые символы"

    for user in users:
        if user["login"] == login:
            return "Пользователь уже существует"

    users.append({
        "login": login,
        "password": password,
        "email": email
    })

    return "Успешная регистрация"


# тест
print(register("user1", "123456", "test@mail.com"))
