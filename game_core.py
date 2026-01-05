"""
Основной модуль игры.
Содержит основные классы персонажей и управление игровым процессом.
"""
import os
import json
from random import randint


class Human:
    """
    Базовый класс для всех персонажей в игре.
    Содержит общие характеристики и методы для игрока и врагов.
    """

    def __init__(self, name, hp, mp, strenght, agility, iq):
        """
        Инициализация базовых характеристик персонажа.

        Args:
            name (str): Имя персонажа
            hp (int): Текущее здоровье
            mp (int): Текущая мана
            strenght (int): Сила персонажа (влияет на урон)
            agility (int): Ловкость персонажа (влияет на уклонение)
            iq (int): Интеллект персонажа (влияет на магию)
        """
        self.name = name
        self.hp = hp
        self.mp = mp
        self.strenght = strenght
        self.agility = agility
        self.iq = iq
        self.mx_hp = hp  # Максимальное здоровье

    @property
    def is_alive(self):
        """
        Свойство для проверки жив ли персонаж.

        Returns:
            bool: True если здоровье больше 0, иначе False
        """
        return self.hp > 0

    def attack(self, damage):
        """
        Метод для получения урона персонажем.
        Урон увеличивается на максимальную характеристику атакующего.

        Args:
            damage (int): Базовый урон атаки
        """
        # Урон увеличивается на самую высокую характеристику атакующего
        self.hp -= damage + max(self.strenght, self.agility, self.iq)
        # Не позволяем здоровью упасть ниже 0
        if self.hp < 0:
            self.hp = 0
        print(f'ХП {self.name}: {self.hp}/{self.mx_hp}')


class Person(Human):
    """
    Класс игрока. Наследует от Human и добавляет игровые механики.
    """

    def __init__(self, name, hp, mp, strenght, agility, iq):
        """
        Инициализация игрока с дополнительными атрибутами.
        """
        super().__init__(name, hp, mp, strenght, agility, iq)
        self.mx_hp = hp  # Максимальное здоровье
        self.mx_mp = mp  # Максимальная мана
        # Словарь оружия: название -> урон
        self.weapons = {'Серебряный меч': 15, 'Деревянный лук': 25}
        self.arrows = 5  # Количество стрел для лука
        self.mx_arrows = 5  # Максимальное количество стрел
        self.artifacts = []  # Список собранных артефактов

    def choice_weapon(self):
        """
        Метод для выбора оружия игроком.

        Returns:
            str: Название выбранного оружия
        """
        print('Выбери 1 из оружий:')
        num_w = 1  # Нумерация для отображения

        # Выводим все доступное оружие
        for name_weapon in self.weapons:
            print(f'{num_w}) {name_weapon}: {self.weapons[name_weapon]} Урона')
            if name_weapon == 'Деревянный лук':
                # Для лука показываем количество стрел
                print(f'   (Осталось стрел: {self.arrows}/{self.mx_arrows})')
            num_w += 1

        print('Для выбора введи номер оружия:')
        # Преобразуем ключи словаря в список для доступа по индексу
        list_keys = list(self.weapons)

        while True:
            try:
                user_input = input("Ваш выбор: ").strip()
                # Проверяем что ввод не пустой
                if not user_input:
                    print("Пожалуйста, введите номер оружия!")
                    continue

                num_weapon = int(user_input)

                # Проверяем что номер в допустимом диапазоне
                if 1 <= num_weapon <= len(list_keys):
                    weapon_name = list_keys[num_weapon - 1]

                    # Особые проверки для лука
                    if weapon_name == 'Деревянный лук':
                        if self.arrows > 0:
                            self.arrows -= 1  # Используем одну стрелу
                            print(f'Выбрано: {weapon_name}')
                            print(f'Осталось стрел: {self.arrows}/{self.mx_arrows}')
                            return weapon_name
                        else:
                            print(f'У деревянного лука закончились стрелы! Выбери другое оружие.')
                            continue  # Предлагаем выбрать снова
                    else:
                        # Для меча никаких дополнительных проверок
                        print(f'Выбрано: {weapon_name}')
                        return weapon_name
                else:
                    print(f'Нет оружия с номером {num_weapon}. Введите от 1 до {len(list_keys)}')

            except ValueError:
                print('Пожалуйста, введите число!')
            except KeyboardInterrupt:
                print("\nВыбор отменен.")
                # Возвращаем меч по умолчанию
                return 'Серебряный меч'

    def healing(self, heal):
        """
        Лечение персонажа.

        Args:
            heal (int): Количество восстанавливаемого здоровья
        """
        if self.hp + heal > self.mx_hp:
            self.hp = self.mx_hp  # Не превышаем максимум
        else:
            self.hp += heal  # Добавляем лечение
        print(f'Восстановлено {heal} ХП! Текущее здоровье: {self.hp}')

    def use_magic(self):
        """
        Использование магии для восстановления здоровья.
        Тратит ману на лечение.
        """
        # Проверяем достаточно ли маны для заклинания
        if self.mp >= 25:
            print(f'Магия восстановления доступна!')
            print(f'Заклинание восстановит 15 ХП, но потратит 25 маны.')
            print(f'Текущие запасы: {self.mp}/{self.mx_mp} маны, {self.hp}/{self.mx_hp} здоровья')
            print('Введи 1 чтобы использовать, 0 чтобы пропустить:')

            while True:
                try:
                    choice = input("Ваш выбор: ").strip()

                    if not choice:
                        print("Пожалуйста, сделайте выбор!")
                        continue

                    flag_magic = int(choice)

                    if flag_magic == 1:
                        self.healing(15)  # Используем лечение
                        self.mp -= 25  # Тратим ману
                        print(f'Потрачено 25 маны. Осталось: {self.mp}/{self.mx_mp}')
                        break
                    elif flag_magic == 0:
                        print('Заклинание не использовано.')
                        break
                    else:
                        print('Пожалуйста, введите 1 или 0!')

                except ValueError:
                    print('Пожалуйста, введите число!')
                except KeyboardInterrupt:
                    print("\nВыбор отменен.")
                    break
        else:
            # Если маны недостаточно, просто выводим сообщение
            print(f'Не хватает маны для заклинания! Нужно 25, есть {self.mp}')


class Enemy(Human):
    """
    Класс врага. Наследует от Human и добавляет ИИ для выбора атак.
    """

    def __init__(self, name, hp, mp, strenght, agility, iq):
        """
        Инициализация врага с его оружием и заклинаниями.
        """
        super().__init__(name, hp, mp, strenght, agility, iq)
        self.mx_hp = hp
        self.mx_mp = mp
        # Словарь оружия врага: название -> урон
        self.weapons = {'Алебарда': 20, 'Булава': 25}
        # Словарь заклинаний врага: название -> урон
        self.spells = {'Огненный взрыв': 25, 'Смертельный шёпот': 30}

    def choice_attack(self):
        """
        Случайный выбор типа атаки для врага.

        Returns:
            int: 1 - атака оружием, 2 - атака заклинанием
        """
        return randint(1, 2)

    def choice_weapon(self, f_choice):
        """
        Выбор оружия для атаки врага.

        Args:
            f_choice (int): Тип выбранной атаки (1 - оружие)

        Returns:
            str or None: Название оружия или None если не выбрано
        """
        if f_choice == 1:  # Если выбрана атака оружием
            w_choice = randint(1, 2)  # Случайный выбор между двумя оружиями
            if w_choice == 1:
                weapon = 'Алебарда'
            else:
                weapon = 'Булава'
            print(f'{self.name} атакует оружием: {weapon}')
            return weapon
        return None  # Если оружие не выбрано

    def choice_spell(self, f_choice):
        """
        Выбор заклинания для атаки врага.

        Args:
            f_choice (int): Тип выбранной атаки (2 - заклинание)

        Returns:
            str or None: Название заклинания или None если не выбрано
        """
        if f_choice == 2:  # Если выбрана атака заклинанием
            s_choice = randint(1, 2)  # Случайный выбор между двумя заклинаниями

            # Проверяем достаточно ли маны для выбранного заклинания
            if s_choice == 1 and self.mp >= 20:
                spell = 'Огненный взрыв'
                self.mp -= 20  # Тратим ману
                print(f'{self.name} атакует заклинанием: {spell}')
                print(f'{self.name} потратил 20 маны!')
                return spell
            elif s_choice == 2 and self.mp >= 25:
                spell = 'Смертельный шёпот'
                self.mp -= 25  # Тратим ману
                print(f'{self.name} атакует заклинанием: {spell}')
                print(f'{self.name} потратил 25 маны!')
                return spell
            else:
                # Если не хватает маны
                print(f'{self.name} пытался использовать магию, но не хватило маны!')
                return None
        return None  # Если заклинание не выбрано


class Game:
    """
    Основной класс игры. Управляет игровым процессом и взаимодействием модулей.
    """

    def __init__(self):
        """
        Инициализация игры с загрузкой необходимых систем.
        """
        # Динамические импорты для избежания циклических зависимостей
        from auth import AuthSystem
        from level_system import LevelSystem

        self.auth_system = AuthSystem()  # Система аутентификации
        self.level_system = LevelSystem()  # Система уровней

        # Ветки инициализируются лениво (при первом использовании)
        self.branch1 = None  # Ветка битвы
        self.branch2 = None  # Ветка головоломок
        self.branch3 = None  # Ветка препятствий

        # Список артефактов для каждой ветки
        self.branch_artifacts = {
            'branch_1': ['Золотое кольцо', 'Доспех дракона', 'Щит света'],
            'branch_2': ['Чаша Грааля', 'Камень судьбы', 'Нить Ариадны'],
            'branch_3': ['Слеза радости', 'Драконье сердце', 'Камень пустоты']
        }

        # Текущий авторизованный пользователь
        self.current_user = None

    def _init_branches(self):
        """
        Ленивая инициализация веток игры.
        Вызывается при первом обращении к ветке.
        """
        if self.branch1 is None:
            from branch1_fight import Branch1Fight
            self.branch1 = Branch1Fight()

        if self.branch2 is None:
            from branch2_puzzles import Branch2Puzzles
            self.branch2 = Branch2Puzzles()

        if self.branch3 is None:
            from branch3_obstacle import Branch3Obstacle
            self.branch3 = Branch3Obstacle()

    def load_user_data(self):
        """
        Загрузка данных текущего пользователя.

        Returns:
            dict or None: Данные пользователя или None если не авторизован
        """
        if self.current_user:
            return self.auth_system.get_user(self.current_user)
        return None

    def get_available_artifacts(self, branch):
        """
        Получение списка артефактов, которые еще не собраны в указанной ветке.

        Args:
            branch (str): Идентификатор ветки ('branch_1', 'branch_2', 'branch_3')

        Returns:
            list: Список доступных для сбора артефактов
        """
        user_data = self.load_user_data()
        if not user_data:
            return []

        # Артефакты, которые уже собраны в этой ветке
        collected = user_data['branch_artifacts'][branch]
        # Все артефакты в этой ветке
        all_artifacts = self.branch_artifacts[branch]

        # Возвращаем только те артефакты, которых еще нет в коллекции
        return [artifact for artifact in all_artifacts if artifact not in collected]

    def is_branch_completed(self, branch):
        """
        Проверка завершена ли ветка (все артефакты собраны).

        Args:
            branch (str): Идентификатор ветки

        Returns:
            bool: True если все артефакты собраны, иначе False
        """
        user_data = self.load_user_data()
        if not user_data:
            return False

        collected = user_data['branch_artifacts'][branch]
        all_artifacts = self.branch_artifacts[branch]

        # Сравниваем количество собранных артефактов с общим количеством
        return len(collected) >= len(all_artifacts)

    def save_artifact(self, artifact, branch):
        """
        Сохранение полученного артефакта для текущего пользователя.

        Args:
            artifact (str): Название артефакта
            branch (str): Идентификатор ветки

        Returns:
            bool: True если сохранение успешно, иначе False
        """
        if not self.current_user:
            print("Ошибка: пользователь не авторизован!")
            return False

        # Сохраняем артефакт через систему уровней
        success = self.level_system.save_artifact(
            self.current_user,
            artifact,
            branch,
            self.auth_system
        )

        if success:
            print(f"\nАртефакт '{artifact}' успешно сохранен!")
            user_data = self.load_user_data()
            print(f"Всего собрано артефактов: {len(user_data['artifacts'])}/9")

            # Проверяем, не нужно ли повысить уровень
            self.level_system.check_level_up(self.current_user, self.auth_system)

        return success

    def show_user_info(self):
        """
        Отображение подробной информации о текущем пользователе.
        """
        if not self.current_user:
            print("Сначала войдите в систему!")
            return

        user_data = self.load_user_data()
        if not user_data:
            print("Ошибка загрузки данных пользователя!")
            return

        print(f"\n{'=' * 50}")
        print(f"ПРОФИЛЬ ИГРОКА: {self.current_user}")
        print(f"{'=' * 50}")
        print(f"Уровень: {user_data['level']}")
        print(f"Всего артефактов: {len(user_data['artifacts'])}/9")

        print(f"\nАртефакты по веткам:")
        for branch_id, branch_name in [
            ('branch_1', 'Ветка 1: Битва с Шараем'),
            ('branch_2', 'Ветка 2: Математические головоломки'),
            ('branch_3', 'Ветка 3: Полоса препятствий')
        ]:
            collected = user_data['branch_artifacts'][branch_id]
            all_artifacts = self.branch_artifacts[branch_id]

            # Статус завершенности ветки
            status = "✓ ЗАВЕРШЕНО" if len(collected) >= len(
                all_artifacts) else f"В процессе ({len(collected)}/{len(all_artifacts)})"
            print(f"\n{branch_name} - {status}")

            # Выводим все артефакты ветки с отметками
            for artifact in all_artifacts:
                if artifact in collected:
                    print(f"  ✓ {artifact}")
                else:
                    print(f"  ○ {artifact}")

        print(f"\nХарактеристики персонажа:")
        print(f"Здоровье: {user_data['stats']['hp']}")
        print(f"Мана: {user_data['stats']['mp']}")
        print(f"Сила: {user_data['stats']['strenght']}")
        print(f"Ловкость: {user_data['stats']['agility']}")
        print(f"Интеллект: {user_data['stats']['iq']}")
        print(f"{'=' * 50}")

    def play_branch_1(self):
        """
        Запуск первой ветки игры (битва с врагом).
        """
        if not self.current_user:
            print("Сначала войдите в систему!")
            return

        if self.is_branch_completed('branch_1'):
            print("Вы уже собрали все артефакты в этой ветке!")
            return

        # Получаем доступные артефакты перед началом
        available_artifacts = self.get_available_artifacts('branch_1')
        if not available_artifacts:
            print("Нет доступных артефактов в этой ветке!")
            return

        # Инициализируем ветку (ленивая загрузка)
        self._init_branches()

        # Загружаем данные пользователя
        user_data = self.load_user_data()

        # Запускаем битву
        print(f"\nДоступные артефакты в этой битве: {', '.join(available_artifacts)}")
        success = self.branch1.start_fight(
            self.current_user,
            user_data['stats'],
            available_artifacts
        )

        # Если битва выиграна
        if success:
            print("\nВы победили! Выберите артефакт из доступных:")

            # Проверяем еще раз доступные артефакты (на случай изменений)
            current_available = self.get_available_artifacts('branch_1')
            if not current_available:
                print("Все артефакты уже собраны!")
                return

            # Показываем список доступных артефактов
            for i, artifact in enumerate(current_available, 1):
                print(f"{i} - {artifact}")

            # Получаем выбор пользователя
            while True:
                try:
                    choice_input = input("\nВаш выбор (или '0' для выхода): ").strip()

                    # Проверяем на выход
                    if choice_input == '0':
                        print("Выбор артефакта отменен.")
                        return

                    if not choice_input:
                        print("Пожалуйста, сделайте выбор!")
                        continue

                    choice = int(choice_input)

                    if 1 <= choice <= len(current_available):
                        selected_artifact = current_available[choice - 1]
                        self.save_artifact(selected_artifact, 'branch_1')
                        break
                    else:
                        print(f"Пожалуйста, введите число от 1 до {len(current_available)}")

                except ValueError:
                    print("Пожалуйста, введите число!")
                except KeyboardInterrupt:
                    print("\nВыбор отменен.")
                    return

    def play_branch_2(self):
        """
        Запуск второй ветки игры (математические головоломки).
        """
        if not self.current_user:
            print("Сначала войдите в систему!")
            return

        if self.is_branch_completed('branch_2'):
            print("Вы уже собрали все артефакты в этой ветке!")
            return

        # Получаем доступные артефакты
        available_artifacts = self.get_available_artifacts('branch_2')
        if not available_artifacts:
            print("Нет доступных артефактов в этой ветке!")
            return

        # Инициализируем ветку
        self._init_branches()

        # Загружаем данные пользователя
        user_data = self.load_user_data()

        # Запускаем головоломки
        print(f"\nДоступные артефакты в этой ветке: {', '.join(available_artifacts)}")
        success = self.branch2.start_puzzles(
            self.current_user,
            user_data['stats'],
            available_artifacts
        )

        # Если головоломки решены
        if success:
            print("\nВсе головоломки решены! Выберите артефакт:")

            current_available = self.get_available_artifacts('branch_2')
            if not current_available:
                print("Все артефакты уже собраны!")
                return

            for i, artifact in enumerate(current_available, 1):
                print(f"{i} - {artifact}")

            while True:
                try:
                    choice_input = input("\nВаш выбор (или '0' для выхода): ").strip()

                    if choice_input == '0':
                        print("Выбор артефакта отменен.")
                        return

                    if not choice_input:
                        print("Пожалуйста, сделайте выбор!")
                        continue

                    choice = int(choice_input)

                    if 1 <= choice <= len(current_available):
                        selected_artifact = current_available[choice - 1]
                        self.save_artifact(selected_artifact, 'branch_2')
                        break
                    else:
                        print(f"Пожалуйста, введите число от 1 до {len(current_available)}")

                except ValueError:
                    print("Пожалуйста, введите число!")
                except KeyboardInterrupt:
                    print("\nВыбор отменен.")
                    return

    def play_branch_3(self):
        """
        Запуск третьей ветки игры (полоса препятствий).
        """
        if not self.current_user:
            print("Сначала войдите в систему!")
            return

        if self.is_branch_completed('branch_3'):
            print("Вы уже собрали все артефакты в этой ветке!")
            return

        # Получаем доступные артефакты
        available_artifacts = self.get_available_artifacts('branch_3')
        if not available_artifacts:
            print("Нет доступных артефактов в этой ветке!")
            return

        # Инициализируем ветку
        self._init_branches()

        # Загружаем данные пользователя
        user_data = self.load_user_data()

        # Запускаем полосу препятствий
        print(f"\nДоступные артефакты в этой ветке: {', '.join(available_artifacts)}")
        success = self.branch3.start_obstacle_course(
            self.current_user,
            user_data['stats'],
            available_artifacts
        )

        # Если препятствия пройдены
        if success:
            print("\nВсе препятствия пройдены! Выберите артефакт:")

            current_available = self.get_available_artifacts('branch_3')
            if not current_available:
                print("Все артефакты уже собраны!")
                return

            for i, artifact in enumerate(current_available, 1):
                print(f"{i} - {artifact}")

            while True:
                try:
                    choice_input = input("\nВаш выбор (или '0' для выхода): ").strip()

                    if choice_input == '0':
                        print("Выбор артефакта отменен.")
                        return

                    if not choice_input:
                        print("Пожалуйста, сделайте выбор!")
                        continue

                    choice = int(choice_input)

                    if 1 <= choice <= len(current_available):
                        selected_artifact = current_available[choice - 1]
                        self.save_artifact(selected_artifact, 'branch_3')
                        break
                    else:
                        print(f"Пожалуйста, введите число от 1 до {len(current_available)}")

                except ValueError:
                    print("Пожалуйста, введите число!")
                except KeyboardInterrupt:
                    print("\nВыбор отменен.")
                    return

    def main_menu(self):
        """
        Главное меню игры. Управляет навигацией между разделами.
        """
        while True:
            print(f"\n{'=' * 50}")
            print("ГЛАВНОЕ МЕНЮ")
            print(f"{'=' * 50}")

            if self.current_user:
                # Меню для авторизованного пользователя
                user_data = self.load_user_data()
                if user_data:
                    print(f"Игрок: {self.current_user}")
                    print(f"Уровень: {user_data['level']}")
                    print(f"Артефактов: {len(user_data['artifacts'])}/9")
                    print(f"{'=' * 50}")

                print("1 - Показать профиль")
                print("2 - Ветка 1: Битва с Шараем")
                print("3 - Ветка 2: Математические головоломки")
                print("4 - Ветка 3: Полоса препятствий")
                print("5 - Сменить пользователя")
                print("6 - Выход из игры")
            else:
                # Меню для неавторизованного пользователя
                print("1 - Войти в аккаунт")
                print("2 - Зарегистрироваться")
                print("3 - Выход из игры")

            print(f"{'=' * 50}")

            try:
                choice = input("\nВыберите действие: ").strip()

                if not choice:
                    print("Пожалуйста, сделайте выбор!")
                    continue

                if self.current_user:
                    # Обработка действий авторизованного пользователя
                    if choice == '1':
                        self.show_user_info()
                    elif choice == '2':
                        self.play_branch_1()
                    elif choice == '3':
                        self.play_branch_2()
                    elif choice == '4':
                        self.play_branch_3()
                    elif choice == '5':
                        self.current_user = None
                        print("Вы вышли из аккаунта.")
                    elif choice == '6':
                        print("\nСпасибо за игру! До свидания!")
                        break
                    else:
                        print("Неверный выбор! Попробуйте снова.")
                else:
                    # Обработка действий неавторизованного пользователя
                    if choice == '1':
                        # Попытка входа
                        username = self.auth_system.login_user()
                        if username:
                            self.current_user = username
                        else:
                            print("Вход не удался. Попробуйте снова.")
                    elif choice == '2':
                        # Регистрация нового пользователя
                        username = self.auth_system.register_user()
                        if username:
                            self.current_user = username
                        else:
                            print("Регистрация не удалась.")
                    elif choice == '3':
                        print("\nСпасибо за игру! До свидания!")
                        break
                    else:
                        print("Неверный выбор! Попробуйте снова.")

            except KeyboardInterrupt:
                print("\n\nИгра прервана пользователем. До свидания!")
                break
            except Exception as e:
                print(f"\nПроизошла ошибка: {e}")
                print("Пожалуйста, попробуйте снова.")
