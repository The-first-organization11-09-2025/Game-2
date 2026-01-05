"""
Модуль для третьей ветки игры - полоса препятствий.
Содержит логику преодоления препятствий с распределением очков.
"""
from random import randint


class Branch3Obstacle:
    """
    Класс для управления третьей веткой игры (полоса препятствий).
    """

    def __init__(self):
        """Инициализация системы препятствий."""
        pass

    def start_obstacle_course(self, username, user_stats, available_artifacts):
        """
        Запуск полосы препятствий для пользователя.

        Args:
            username (str): Имя пользователя
            user_stats (dict): Характеристики персонажа
            available_artifacts (list): Доступные для получения артефакты

        Returns:
            bool: True если все препятствия пройдены, иначе False
        """
        print(f"\n{'=' * 50}")
        print("ВЕТКА 3: ПОЛОСА ПРЕПЯТСТВИЙ")
        print(f"{'=' * 50}")
        print("Пройдите 2 этапа полосы препятствий!")
        print("Правила игры:")
        print("  1. У вас есть 25 очков на всю полосу")
        print("  2. Распределите очки между двумя прыжками")
        print("  3. Каждый прыжок = ваши очки + случайная удача (1-15)")
        print("  4. Первое препятствие: нужно ≥15 очков")
        print("  5. Второе препятствие: нужно ≥20 очков")
        print(f"{'=' * 50}")

        print(f"\nДоступные артефакты: {', '.join(available_artifacts)}")
        print("Пройдите оба препятствия чтобы получить артефакт!\n")

        total_points = 25
        print(f"Ваш начальный запас очков: {total_points}")

        input("Нажмите Enter чтобы начать...")

        # Этап 1: Первое препятствие
        print(f"\n{'=' * 40}")
        print("ПРЕПЯТСТВИЕ 1")
        print(f"{'=' * 40}")
        print("Цель: набрать ≥15 очков за прыжок")
        print(f"Доступно очков: {total_points}")

        # Получаем от пользователя количество очков для первого прыжка
        points1 = self._get_user_points("первый прыжок", total_points)
        print(f"\nВы потратили {points1} очков на первый прыжок")

        # Добавляем случайную удачу
        luck1 = randint(1, 15)
        total1 = points1 + luck1

        print(f"\nРезультат первого прыжка:")
        print(f"   Ваши очки: {points1}")
        print(f"   Удача: +{luck1}")
        print(f"   Итого: {total1} очков")
        print(f"   Требуется: 15 очков")

        if total1 >= 15:
            print(f"\nПЕРВОЕ ПРЕПЯТСТВИЕ ПРЕОДОЛЕНО!")
            remaining_points = total_points - points1

            # Этап 2: Второе препятствие
            print(f"\n{'=' * 40}")
            print("ПРЕПЯТСТВИЕ 2")
            print(f"{'=' * 40}")
            print("Цель: набрать ≥20 очков за прыжок")
            print(f"Осталось очков: {remaining_points}")

            # Получаем очки для второго прыжка
            points2 = self._get_user_points("второй прыжок", remaining_points)
            print(f"\nВы потратили {points2} очков на второй прыжок")

            # Добавляем случайную удачу
            luck2 = randint(1, 15)
            total2 = points2 + luck2

            print(f"\nРезультат второго прыжка:")
            print(f"   Ваши очки: {points2}")
            print(f"   Удача: +{luck2}")
            print(f"   Итого: {total2} очков")
            print(f"   Требуется: 20 очков")

            if total2 >= 20:
                print(f"\n{'=' * 50}")
                print("ВСЕ ПРЕПЯТСТВИЯ ПРОЙДЕНЫ!")
                print(f"{'=' * 50}")
                print("Итоговые результаты:")
                print(f"   Препятствие 1: {total1}/15 очков {'✅' if total1 >= 15 else '❌'}")
                print(f"   Препятствие 2: {total2}/20 очков {'✅' if total2 >= 20 else '❌'}")
                print(f"   Потрачено очков: {points1 + points2}/25")
                print(f"   Осталось очков: {remaining_points - points2}")
                print(f"\nОтличная работа! Вы мастерски распределили очки!")
                return True
            else:
                print(f"\nНе удалось преодолеть второе препятствие.")
                print(f"Нужно 20 очков, а у вас {total2}.")
                print(f"Совет: В следующий раз выделите больше очков на сложные препятствия.")
                return False
        else:
            print(f"\nНе удалось преодолеть первое препятствие.")
            print(f"Нужно 15 очков, а у вас {total1}.")
            print(f"Совет: Не стоит экономить очки на первом препятствии.")
            return False

    def _get_user_points(self, jump_name, max_points):
        """
        Получение от пользователя количества очков для прыжка.

        Args:
            jump_name (str): Название прыжка
            max_points (int): Максимально доступное количество очков

        Returns:
            int: Количество выбранных очков
        """
        print(f"\nРаспределение очков для {jump_name}:")
        print(f"Доступно очков: 0 - {max_points}")
        print("Совет: Учитывайте сложность препятствия!")

        while True:
            try:
                points_input = input(f"Сколько очков потратить на {jump_name}? ").strip()

                # Проверяем что ввод не пустой
                if not points_input:
                    print("Пожалуйста, введите количество очков!")
                    continue

                points = int(points_input)

                # Проверяем диапазон
                if points < 0:
                    print("Количество очков не может быть отрицательным!")
                    continue

                if points > max_points:
                    print(f"У вас только {max_points} очков!")
                    print(f"   Пожалуйста, введите число от 0 до {max_points}")
                    continue

                # Дополнительные подсказки
                if jump_name == "первый прыжок" and points < 5:
                    print("Мало очков для первого препятствия! Нужно минимум 15.")
                    confirm = input("Все равно продолжить? (да/нет): ").strip().lower()
                    if confirm not in ['да', 'yes', 'y', 'д']:
                        continue

                if jump_name == "второй прыжок" and points < 10:
                    print("Очень мало очков для второго препятствия! Нужно минимум 20.")
                    confirm = input("Все равно продолжить? (да/нет): ").strip().lower()
                    if confirm not in ['да', 'yes', 'y', 'д']:
                        continue

                return points

            except ValueError:
                print("Пожалуйста, введите целое число!")
                continue
            except KeyboardInterrupt:
                print("\n\nРаспределение очков отменено.")
                # Возвращаем 0 очков по умолчанию
                return 0
