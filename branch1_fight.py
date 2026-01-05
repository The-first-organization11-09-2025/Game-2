"""
Модуль для первой ветки игры - битва с врагом.
Содержит логику сражения с Шараем.
"""
from random import randint


class Branch1Fight:
    """
    Класс для управления первой веткой игры (битва).
    Использует внутренние классы для избежания циклических импортов.
    """

    def __init__(self):
        """Инициализация ветки битвы."""
        pass

    def start_fight(self, username, user_stats, available_artifacts):
        """
        Запуск битвы с врагом.

        Args:
            username (str): Имя пользователя
            user_stats (dict): Характеристики персонажа
            available_artifacts (list): Доступные для получения артефакты

        Returns:
            bool: True если битва выиграна, иначе False
        """
        print(f"\n{'=' * 50}")
        print("ВЕТКА 1: БИТВА С ШАРАЕМ")
        print(f"{'=' * 50}")
        print("Вы столкнулись с могущественным врагом - Шараем!")
        print("Это жестокий и коварный противник.")
        print("Подготовьтесь к битве!\n")

        # Создаем игрока
        player = self.Player(
            username,
            user_stats['hp'],
            user_stats['mp'],
            user_stats['strenght'],
            user_stats['agility'],
            user_stats['iq']
        )

        # Создаем врага
        enemy = self.Enemy('Шарай', 175, 125, 2, 3, 2)

        print(f"Битва началась: {player.name} vs {enemy.name}")
        print(f"Здоровье {player.name}: {player.hp}/{player.mx_hp}")
        print(f"Здоровье {enemy.name}: {enemy.hp}/{enemy.mx_hp}")
        print(f"Стрелы: {player.arrows}/{player.mx_arrows}")
        print(f"{'=' * 50}\n")

        input("Нажмите Enter чтобы начать битву...")

        round_num = 1
        # Основной цикл битвы
        while enemy.is_alive and player.is_alive:
            print(f"\n{'=' * 30}")
            print(f"РАУНД {round_num}")
            print(f"{'=' * 30}")

            # Ход игрока
            if player.is_alive:
                print(f"\nХод {player.name}:")
                # Игрок выбирает оружие и атакует
                weapon_name = player.choice_weapon()
                if weapon_name:
                    weapon_damage = player.weapons[weapon_name]
                    print(f"{player.name} атакует {enemy.name} с помощью {weapon_name}!")
                    enemy.attack(weapon_damage)

                # Игрок может использовать магию
                player.use_magic()

            # Проверяем не побежден ли враг
            if not enemy.is_alive:
                break

            # Ход врага
            if enemy.is_alive:
                print(f"\nХод {enemy.name}:")
                # Враг выбирает тип атаки
                attack_type = enemy.choice_attack()

                if attack_type == 1:  # Атака оружием
                    weapon_name = enemy.choice_weapon(attack_type)
                    if weapon_name:
                        weapon_damage = enemy.weapons[weapon_name]
                        print(f"{enemy.name} атакует {player.name} с помощью {weapon_name}!")
                        player.attack(weapon_damage)
                else:  # Атака заклинанием
                    spell_name = enemy.choice_spell(attack_type)
                    if spell_name:
                        spell_damage = enemy.spells[spell_name]
                        print(f"{enemy.name} использует заклинание {spell_name}!")
                        player.attack(spell_damage)

            # Вывод статуса после раунда
            print(f"\nСтатус после раунда {round_num}:")
            print(f"{player.name}: {player.hp}/{player.mx_hp}")
            print(f"{player.name}: {player.mp}/{player.mx_mp}")
            print(f"{enemy.name}: {enemy.hp}/{enemy.mx_hp}")
            print(f"{enemy.name}: {enemy.mp}/{enemy.mx_mp}")

            round_num += 1

            # Пауза между раундами
            if enemy.is_alive and player.is_alive:
                input("\nНажмите Enter для продолжения...")

        # Определение победителя
        if player.is_alive:
            print(f"\n{'=' * 50}")
            print(f"ПОБЕДА! {enemy.name} побежден!")
            print(f"{'=' * 50}")
            print(f"Ваше здоровье: {player.hp}/{player.mx_hp}")
            print(f"Ваша мана: {player.mp}/{player.mx_mp}")
            print(f"Осталось стрел: {player.arrows}/{player.mx_arrows}")
            print(f"\nДоступные артефакты: {', '.join(available_artifacts)}")
            return True
        else:
            print(f"\n{'=' * 50}")
            print(f"ПОРАЖЕНИЕ! {enemy.name} победил!")
            print(f"{'=' * 50}")
            print("Не отчаивайтесь! Попробуйте снова!")
            print("Может быть, в следующий раз вам повезет больше.")
            return False

    class Player:
        """
        Внутренний класс игрока для битвы.
        Упрощенная версия Person из game_core.py.
        """

        def __init__(self, name, hp, mp, strenght, agility, iq):
            self.name = name
            self.hp = hp
            self.mp = mp
            self.strenght = strenght
            self.agility = agility
            self.iq = iq
            self.mx_hp = hp
            self.mx_mp = mp
            self.weapons = {'Серебряный меч': 15, 'Деревянный лук': 25}
            self.arrows = 5
            self.mx_arrows = 5

        @property
        def is_alive(self):
            return self.hp > 0

        def attack(self, damage):
            self.hp -= damage + max(self.strenght, self.agility, self.iq)
            if self.hp < 0:
                self.hp = 0
            print(f'ХП {self.name}: {self.hp}/{self.mx_hp}')

        def choice_weapon(self):
            print('Выберите оружие:')
            weapons_list = list(self.weapons.items())

            for i, (name, damage) in enumerate(weapons_list, 1):
                if name == 'Деревянный лук':
                    print(f'{i}) {name}: {damage} урона (стрел: {self.arrows}/{self.mx_arrows})')
                else:
                    print(f'{i}) {name}: {damage} урона')

            while True:
                try:
                    choice = input("Ваш выбор (1-2): ").strip()
                    if not choice:
                        print("Пожалуйста, выберите оружие!")
                        continue

                    num_weapon = int(choice)

                    if num_weapon == 1:
                        print(f"Выбрано: Серебряный меч")
                        return 'Серебряный меч'
                    elif num_weapon == 2:
                        if self.arrows > 0:
                            self.arrows -= 1
                            print(f"Выбрано: Деревянный лук")
                            print(f"Осталось стрел: {self.arrows}/{self.mx_arrows}")
                            return 'Деревянный лук'
                        else:
                            print("У лука закончились стрелы! Выберите меч.")
                            print(f"Выбрано: Серебряный меч (по умолчанию)")
                            return 'Серебряный меч'
                    else:
                        print("Пожалуйста, выберите 1 или 2!")

                except ValueError:
                    print("Пожалуйста, введите число!")
                except KeyboardInterrupt:
                    print("\nВыбор отменен. Используется меч по умолчанию.")
                    return 'Серебряный меч'

        def healing(self, heal):
            if self.hp + heal > self.mx_hp:
                self.hp = self.mx_hp
            else:
                self.hp += heal
            print(f"Восстановлено {heal} ХП! Текущее здоровье: {self.hp}")

        def use_magic(self):
            if self.mp >= 25:
                print(f"\n🔮 Доступна магия восстановления!")
                print(f"Заклинание восстановит 15 ХП, но потратит 25 маны.")
                print(f"Текущие запасы: {self.mp}/{self.mx_mp} маны")
                print("Использовать магию? (1 - да, 0 - нет)")

                while True:
                    try:
                        choice = input("Ваш выбор: ").strip()
                        if choice == '1':
                            self.healing(15)
                            self.mp -= 25
                            print(f"Потрачено 25 маны. Осталось: {self.mp}/{self.mx_mp}")
                            return
                        elif choice == '0':
                            print("Магия не использована.")
                            return
                        else:
                            print("Пожалуйста, введите 1 или 0!")
                    except ValueError:
                        print("Пожалуйста, введите число!")
                    except KeyboardInterrupt:
                        print("\nВыбор отменен.")
                        return
            else:
                # Автоматически не используем магию если маны недостаточно
                pass

    class Enemy:
        """
        Внутренний класс врага для битвы.
        Упрощенная версия Enemy из game_core.py.
        """

        def __init__(self, name, hp, mp, strenght, agility, iq):
            self.name = name
            self.hp = hp
            self.mp = mp
            self.strenght = strenght
            self.agility = agility
            self.iq = iq
            self.mx_hp = hp
            self.mx_mp = mp
            self.weapons = {'Алебарда': 20, 'Булава': 25}
            self.spells = {'Огненный взрыв': 25, 'Смертельный шёпот': 30}

        @property
        def is_alive(self):
            return self.hp > 0

        def attack(self, damage):
            self.hp -= damage + max(self.strenght, self.agility, self.iq)
            if self.hp < 0:
                self.hp = 0
            print(f'ХП {self.name}: {self.hp}/{self.mx_hp}')

        def choice_attack(self):
            return randint(1, 2)

        def choice_weapon(self, f_choice):
            if f_choice == 1:
                w_choice = randint(1, 2)
                if w_choice == 1:
                    return 'Алебарда'
                else:
                    return 'Булава'
            return None

        def choice_spell(self, f_choice):
            if f_choice == 2:
                s_choice = randint(1, 2)
                if s_choice == 1 and self.mp >= 20:
                    self.mp -= 20
                    return 'Огненный взрыв'
                elif s_choice == 2 and self.mp >= 25:
                    self.mp -= 25
                    return 'Смертельный шёпот'
            return None