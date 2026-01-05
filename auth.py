"""
Модуль для регистрации и авторизации пользователей.
Управляет учетными записями игроков.
"""
import os
import json
from random import randint


class AuthSystem:
    """
    Система аутентификации пользователей.
    Отвечает за регистрацию, авторизацию и управление данными пользователей.
    """

    def __init__(self):
        """
        Инициализация системы аутентификации.
        Загружает данные пользователей из файла или создает новый.
        """
        self.users_file = 'users.json'  # Файл для хранения данных
        self.users = self.load_users()  # Загружаем существующих пользователей

    def load_users(self):
        """
        Загрузка данных пользователей из JSON файла.

        Returns:
            dict: Словарь с данными пользователей или пустой словарь если файл не существует
        """
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                # Если файл поврежден или его нельзя прочитать
                print(f"Ошибка загрузки файла пользователей: {e}")
                print("Создаю новую базу данных пользователей...")
                return {}
        return {}  # Файл не существует

    def save_users(self):
        """Сохранение данных пользователей в JSON файл."""
        try:
            # Создаем резервную копию если файл существует
            if os.path.exists(self.users_file):
                backup_file = self.users_file + '.backup'
                if os.path.exists(backup_file):
                    os.remove(backup_file)
                os.rename(self.users_file, backup_file)

            # Сохраняем данные
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump(self.users, f, ensure_ascii=False, indent=2)
            return True
        except IOError as e:
            print(f"Ошибка сохранения файла пользователей: {e}")
            return False

    def register_user(self):
        """
        Регистрация нового пользователя.

        Returns:
            str or None: Имя пользователя если регистрация успешна, иначе None
        """
        print(f"\n{'=' * 50}")
        print("РЕГИСТРАЦИЯ НОВОГО ПОЛЬЗОВАТЕЛЯ")
        print(f"{'=' * 50}")

        while True:
            # Ввод имени пользователя
            username = input("Введите имя пользователя: ").strip()

            # Проверки имени пользователя
            if not username:
                print("Имя пользователя не может быть пустым!")
                continue

            if len(username) < 3:
                print("Имя пользователя должно содержать минимум 3 символа!")
                continue

            if len(username) > 20:
                print("Имя пользователя не должно превышать 20 символов!")
                continue

            # Проверка на существующего пользователя
            if username in self.users:
                print(f"Пользователь '{username}' уже существует!")

                # Предлагаем выбор
                print("\nВыберите действие:")
                print("1 - Войти в существующий аккаунт")
                print("2 - Выбрать другое имя")
                print("3 - Отмена регистрации")

                choice = input("Ваш выбор: ").strip()
                if choice == '1':
                    return self.login_user()
                elif choice == '2':
                    continue
                elif choice == '3':
                    return None
                else:
                    print("Неверный выбор. Продолжаем регистрацию...")
                continue

            # Ввод пароля
            while True:
                password = input("Введите пароль: ").strip()
                if not password:
                    print("Пароль не может быть пустым!")
                    continue

                if len(password) < 4:
                    print("Пароль должен содержать минимум 4 символа!")
                    continue
                break

            # Подтверждение пароля
            password_confirm = input("Подтвердите пароль: ").strip()
            if password != password_confirm:
                print("Пароли не совпадают! Попробуйте снова.")
                continue

            # Создание учетной записи
            self.users[username] = {
                'password': password,
                'level': 1,
                'artifacts': [],
                'branch_artifacts': {
                    'branch_1': [],
                    'branch_2': [],
                    'branch_3': []
                },
                'stats': {
                    'hp': 150,
                    'mp': 100,
                    'strenght': randint(1, 3),  # Сбалансированные характеристики
                    'agility': randint(1, 3),
                    'iq': randint(1, 3)
                }
            }

            # Сохранение данных
            if self.save_users():
                print(f"\nРегистрация успешна! Добро пожаловать, {username}!")
                print(f"\nВаши начальные характеристики:")
                print(f"Здоровье: {self.users[username]['stats']['hp']}")
                print(f"Мана: {self.users[username]['stats']['mp']}")
                print(f"Сила: {self.users[username]['stats']['strenght']}")
                print(f"Ловкость: {self.users[username]['stats']['agility']}")
                print(f"Интеллект: {self.users[username]['stats']['iq']}")
                print(f"\nЦель: собрать все 9 артефактов!")
                print(f"{'=' * 50}")
                return username
            else:
                print("Ошибка сохранения данных пользователя!")
                return None

    def login_user(self):
        """
        Авторизация существующего пользователя.

        Returns:
            str or None: Имя пользователя если авторизация успешна, иначе None
        """
        print(f"\n{'=' * 50}")
        print("ВХОД В АККАУНТ")
        print(f"{'=' * 50}")

        attempts = 3  # Количество попыток для входа

        while attempts > 0:
            # Ввод учетных данных
            username = input("Введите имя пользователя: ").strip()
            password = input("Введите пароль: ").strip()

            # Проверка учетных данных
            if username in self.users and self.users[username]['password'] == password:
                print(f"\nАвторизация успешна! Добро пожаловать, {username}!")
                print(f"Текущий уровень: {self.users[username]['level']}")
                print(f"Собрано артефактов: {len(self.users[username]['artifacts'])}/9")
                print(f"{'=' * 50}")
                return username
            else:
                attempts -= 1
                print(f"\nНеверное имя пользователя или пароль!")

                if attempts > 0:
                    print(f"Осталось попыток: {attempts}")
                    print("\nВыберите действие:")
                    print("1 - Попробовать снова")
                    print("2 - Зарегистрироваться")
                    print("3 - Вернуться в главное меню")

                    choice = input("Ваш выбор: ").strip()
                    if choice == '2':
                        return self.register_user()
                    elif choice == '3':
                        return None
                    # Если выбрано 1 или что-то другое, продолжаем попытки входа
                else:
                    print("Превышено количество попыток входа.")
                    print("Пожалуйста, попробуйте позже или восстановите доступ.")
                    return None

        return None

    def get_user(self, username):
        """
        Получение данных пользователя.

        Args:
            username (str): Имя пользователя

        Returns:
            dict or None: Данные пользователя или None если пользователь не найден
        """
        return self.users.get(username)

    def update_user(self, username, user_data):
        """
        Обновление данных пользователя.

        Args:
            username (str): Имя пользователя
            user_data (dict): Новые данные пользователя

        Returns:
            bool: True если обновление успешно, иначе False
        """
        if username in self.users:
            self.users[username] = user_data
            return self.save_users()
        return False
