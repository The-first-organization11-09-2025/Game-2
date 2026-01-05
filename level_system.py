"""
Модуль системы уровней.
Управляет повышением уровней и сбором артефактов.
"""
import os
import json


class LevelSystem:
    """
    Система уровней игры.
    Отслеживает сбор артефактов и повышение уровней игроков.
    """

    def __init__(self):
        """
        Инициализация системы уровней.
        """
        # Создаем директорию для файлов артефактов если её нет
        os.makedirs('artifact_files', exist_ok=True)

    def save_artifact(self, username, artifact, branch, auth_system):
        """
        Сохранение артефакта для пользователя.

        Args:
            username (str): Имя пользователя
            artifact (str): Название артефакта
            branch (str): Идентификатор ветки
            auth_system (AuthSystem): Система аутентификации

        Returns:
            bool: True если артефакт успешно сохранен, иначе False
        """
        # Загружаем данные пользователя
        user_data = auth_system.get_user(username)
        if not user_data:
            print(f"Ошибка: пользователь '{username}' не найден!")
            return False

        # Проверяем, есть ли уже такой артефакт в общей коллекции
        if artifact in user_data['artifacts']:
            print(f"У вас уже есть артефакт '{artifact}'!")
            return False

        # Проверяем, есть ли такой артефакт в этой ветке
        if artifact in user_data['branch_artifacts'][branch]:
            print(f"Вы уже получали артефакт '{artifact}' в этой ветке!")
            return False

        # Проверяем, существует ли такой артефакт в игре
        valid_artifacts = {
            'branch_1': ['Золотое кольцо', 'Доспех дракона', 'Щит света'],
            'branch_2': ['Чаша Грааля', 'Камень судьбы', 'Нить Ариадны'],
            'branch_3': ['Слеза радости', 'Драконье сердце', 'Камень пустоты']
        }

        if artifact not in valid_artifacts.get(branch, []):
            print(f"Ошибка: артефакт '{artifact}' не существует в ветке '{branch}'!")
            return False

        # Добавляем артефакт в коллекции
        user_data['artifacts'].append(artifact)
        user_data['branch_artifacts'][branch].append(artifact)

        # Сохраняем изменения
        if not auth_system.update_user(username, user_data):
            print("Ошибка сохранения данных пользователя!")
            return False

        # Сохраняем в отдельный файл для пользователя (логирование)
        self._save_to_artifact_file(username, artifact, user_data['level'], branch)

        return True

    def _save_to_artifact_file(self, username, artifact, level, branch):
        """
        Сохранение информации об артефакте в файл пользователя.

        Args:
            username (str): Имя пользователя
            artifact (str): Название артефакта
            level (int): Уровень игрока
            branch (str): Идентификатор ветки
        """
        user_file = f"{username}_artifacts.txt"

        # Соответствие идентификаторов веток и их названий
        branch_names = {
            'branch_1': 'Битва с Шараем',
            'branch_2': 'Математические головоломки',
            'branch_3': 'Полоса препятствий'
        }

        branch_name = branch_names.get(branch, 'Неизвестная ветка')
        file_path = os.path.join('artifact_files', user_file)

        try:
            # Если файл не существует, создаем его с заголовком
            if not os.path.exists(file_path):
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(f"{'=' * 50}\n")
                    f.write(f"ИСТОРИЯ АРТЕФАКТОВ ИГРОКА: {username}\n")
                    f.write(f"{'=' * 50}\n\n")
                    f.write(f"НАЧАЛО УРОВНЯ {level}\n")
                    f.write(f"{'=' * 30}\n\n")

            # Добавляем запись об артефакте
            with open(file_path, 'a', encoding='utf-8') as f:
                f.write(f"Артефакт получен: {artifact}\n")
                f.write(f"  Уровень: {level}\n")
                f.write(f"  Ветка: {branch_name}\n")
                f.write(f"  Дата: {self._get_current_timestamp()}\n")
                f.write("-" * 40 + "\n\n")

        except IOError as e:
            print(f"Ошибка записи в файл артефактов: {e}")

    def _get_current_timestamp(self):
        """
        Получение текущей даты и времени в читаемом формате.

        Returns:
            str: Текущая дата и время
        """
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def check_level_up(self, username, auth_system):
        """
        Проверка условий для повышения уровня.
        Уровень повышается при сборе всех 9 артефактов.

        Args:
            username (str): Имя пользователя
            auth_system (AuthSystem): Система аутентификации

        Returns:
            bool: True если уровень повышен, иначе False
        """
        user_data = auth_system.get_user(username)
        if not user_data:
            return False

        total_artifacts = len(user_data['artifacts'])

        # Проверяем, собраны ли все 9 артефактов
        if total_artifacts >= 9:
            current_level = user_data['level']
            new_level = current_level + 1

            # Поздравительное сообщение
            print(f"\n{'=' * 60}")
            print(f"ПОЗДРАВЛЯЕМ, {username}!")
            print(f"{'=' * 60}")
            print(f"Вы собрали ВСЕ {total_artifacts} артефактов!")
            print(f"Повышение уровня с {current_level} до {new_level}!")
            print(f"{'=' * 60}")

            # Сохраняем достижение в отдельный файл
            self._save_level_up_record(username, current_level, new_level)

            # Очищаем файл артефактов для нового уровня
            self._clear_artifact_file(username, new_level)

            # Обнуляем артефакты для нового уровня
            # ВАЖНО: характеристики персонажа НЕ меняются (по требованию игры)
            user_data['artifacts'] = []
            user_data['branch_artifacts'] = {
                'branch_1': [],
                'branch_2': [],
                'branch_3': []
            }
            user_data['level'] = new_level

            # Сохраняем изменения
            if not auth_system.update_user(username, user_data):
                print("Ошибка сохранения данных при повышении уровня!")
                return False

            print(f"\nВаш новый уровень: {new_level}")
            print("Артефакты сброшены для нового уровня!")
            print("Продолжайте собирать артефакты снова!")
            print(f"{'=' * 60}\n")

            return True

        return False

    def _save_level_up_record(self, username, old_level, new_level):
        """
        Сохранение записи о повышении уровня в отдельный файл.

        Args:
            username (str): Имя пользователя
            old_level (int): Старый уровень
            new_level (int): Новый уровень
        """
        record_file = os.path.join('artifact_files', 'level_up_records.txt')

        try:
            with open(record_file, 'a', encoding='utf-8') as f:
                f.write(f"{'=' * 50}\n")
                f.write(f"Игрок: {username}\n")
                f.write(f"Повышение уровня: {old_level} → {new_level}\n")
                f.write(f"Дата: {self._get_current_timestamp()}\n")
                f.write(f"{'=' * 50}\n\n")
        except IOError as e:
            print(f"Ошибка записи в файл достижений: {e}")

    def _clear_artifact_file(self, username, new_level):
        """
        Очистка файла артефактов при повышении уровня.

        Args:
            username (str): Имя пользователя
            new_level (int): Новый уровень игрока
        """
        user_file = f"{username}_artifacts.txt"
        file_path = os.path.join('artifact_files', user_file)

        try:
            # Создаем файл с информацией о новом уровне
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(f"{'=' * 50}\n")
                f.write(f"ИСТОРИЯ АРТЕФАКТОВ ИГРОКА: {username}\n")
                f.write(f"{'=' * 50}\n\n")
                f.write(f"НАЧАЛО УРОВНЯ {new_level}\n")
                f.write(f"{'=' * 30}\n\n")
                f.write(f"Предыдущий уровень завершен!\n")
                f.write(f"Все артефакты собраны!\n")
                f.write(f"Начинаем уровень {new_level}...\n\n")
        except IOError as e:
            print(f"Ошибка очистки файла артефактов: {e}")

    def get_user_progress(self, username, auth_system):
        """
        Получение информации о прогрессе пользователя.

        Args:
            username (str): Имя пользователя
            auth_system (AuthSystem): Система аутентификации

        Returns:
            dict: Информация о прогрессе пользователя или None если ошибка
        """
        user_data = auth_system.get_user(username)
        if not user_data:
            return None

        return {
            'level': user_data['level'],
            'total_artifacts': len(user_data['artifacts']),
            'artifacts_needed': 9 - len(user_data['artifacts']),
            'branch_progress': {
                'branch_1': len(user_data['branch_artifacts']['branch_1']),
                'branch_2': len(user_data['branch_artifacts']['branch_2']),
                'branch_3': len(user_data['branch_artifacts']['branch_3'])
            },
            'stats': user_data['stats']
        }
