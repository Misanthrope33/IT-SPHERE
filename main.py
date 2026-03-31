users = []


def register(login, password, email):
    if not login:
        return "Ошибка: пустой логин"

    if len(login) < 3:
        return "Ошибка: логин слишком короткий"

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

    return "Регистрация прошла успешно!"  # изменено


def login_user(login, password):
    for user in users:
        if user["login"] == login and user["password"] == password:
            return "Успешный вход"
    return "Ошибка входа"


# тест
print(register("user2", "123456", "test2@mail.com"))
print(login_user("user2", "123456"))