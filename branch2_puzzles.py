"""
Модуль для второй ветки игры - математические головоломки.
Содержит логику решения уравнений на время.
"""
from random import randint
from time import time


class Branch2Puzzles:
    """
    Класс для управления второй веткой игры (головоломки).
    """

    def __init__(self):
        """Инициализация системы головоломок."""
        pass

    def start_puzzles(self, username, user_stats, available_artifacts):
        """
        Запуск головоломок для пользователя.

        Args:
            username (str): Имя пользователя
            user_stats (dict): Характеристики персонажа
            available_artifacts (list): Доступные для получения артефакты

        Returns:
            bool: True если все головоломки решены вовремя, иначе False
        """
        print(f"\n{'=' * 50}")
        print("ВЕТКА 2: МАТЕМАТИЧЕСКИЕ ГОЛОВОЛОМКИ")
        print(f"{'=' * 50}")
        print("Решите 3 уравнения за ограниченное время!")
        print("Правила:")
        print("  1. Округляйте ответы до десятых (например: 5.5, 3.2)")
        print("  2. Используйте точку как разделитель (не запятую)")
        print("  3. У вас будет разное время на каждое уравнение")
        print("  4. Можно использовать калькулятор или бумагу для расчетов")
        print(f"{'=' * 50}")

        input("Нажмите Enter чтобы начать...")

        print(f"\nДоступные артефакты: {', '.join(available_artifacts)}")
        print("Решите все уравнения чтобы получить артефакт!\n")

        # Головоломка 1: Простое уравнение
        puzzle1_success = self._puzzle_simple_equation()
        if not puzzle1_success:
            print("\nВы не справились с первым уравнением!")
            print("Попробуйте снова, будьте внимательнее!")
            return False

        # Головоломка 2: Уравнение с умножением
        puzzle2_success = self._puzzle_multiplication_equation()
        if not puzzle2_success:
            print("\nВы не справились со вторым уравнением!")
            print("Не отчаивайтесь, математика требует практики!")
            return False

        # Головоломка 3: Квадратное уравнение
        puzzle3_success = self._puzzle_quadratic_equation()
        if not puzzle3_success:
            print("\nВы не справились с третьим уравнением!")
            print("Это было сложное уравнение, попробуйте еще раз!")
            return False

        # Все головоломки решены успешно
        print(f"\n{'=' * 50}")
        print("ВСЕ ГОЛОВОЛОМКИ РЕШЕНЫ УСПЕШНО!")
        print(f"{'=' * 50}")
        print("Вы доказали свои математические способности!")
        return True

    def _puzzle_simple_equation(self):
        """
        Первая головоломка: простое уравнение.

        Returns:
            bool: True если решено вовремя и правильно, иначе False
        """
        # Генерируем случайные коэффициенты
        a = randint(1, 20)
        b = randint(1, 15)
        c = randint(1, 15)

        # Вычисляем правильный ответ: x + a = b + c => x = (b + c) - a
        correct_answer = round(((b + c) - a), 1)

        print(f"\n{'=' * 40}")
        print("ГОЛОВОЛОМКА 1: Простое уравнение")
        print(f"{'=' * 40}")
        print(f"Уравнение: x + {a} = {b} + {c}")
        print(f"Время: 25 секунд")
        print("Введите ответ (округлите до десятых, например: 7.5):")

        start_time = time()
        time_limit = 25

        while True:
            # Проверяем не вышло ли время
            elapsed_time = time() - start_time
            if elapsed_time > time_limit:
                print(f"\nВремя вышло! Вы потратили {round(elapsed_time, 1)} секунд")
                print(f"Правильный ответ был: {correct_answer}")
                return False

            # Показываем оставшееся время
            remaining = time_limit - elapsed_time
            if remaining < 5:
                print(f"\nОсталось времени: {round(remaining, 1)} сек. Торопитесь!")

            try:
                answer_input = input("Ответ: ").strip()

                # Проверяем что ввод не пустой
                if not answer_input:
                    print("Пожалуйста, введите ответ!")
                    continue

                # Пробуем преобразовать в число
                user_answer = float(answer_input)
                elapsed_time = time() - start_time

                # Проверяем правильность ответа
                if abs(user_answer - correct_answer) < 0.05:  # Допуск 0.05
                    print(f"Правильно! Вы справились за {round(elapsed_time, 1)} секунд")
                    return True
                else:
                    print(f"Неверно! Вы потратили {round(elapsed_time, 1)} секунд")
                    print(f"Правильный ответ: {correct_answer}")
                    return False

            except ValueError:
                print("Пожалуйста, введите число! Например: 5.5 или 12.0")
                continue
            except KeyboardInterrupt:
                print("\n\nРешение отменено пользователем.")
                return False

    def _puzzle_multiplication_equation(self):
        """
        Вторая головоломка: уравнение с умножением.

        Returns:
            bool: True если решено вовремя и правильно, иначе False
        """
        # Генерируем случайные коэффициенты
        a = randint(1, 10)
        b = randint(1, 10)
        c = randint(1, 10)

        # Вычисляем правильный ответ: a*x = b + c => x = (b + c) / a
        correct_answer = round(((b + c) / a), 1)

        print(f"\n{'=' * 40}")
        print("ГОЛОВОЛОМКА 2: Уравнение с умножением")
        print(f"{'=' * 40}")
        print(f"Уравнение: {a} * x = {b} + {c}")
        print(f"Время: 15 секунд")
        print("Введите ответ (округлите до десятых):")

        start_time = time()
        time_limit = 15

        while True:
            elapsed_time = time() - start_time
            if elapsed_time > time_limit:
                print(f"\nВремя вышло! Вы потратили {round(elapsed_time, 1)} секунд")
                print(f"Правильный ответ был: {correct_answer}")
                return False

            remaining = time_limit - elapsed_time
            if remaining < 3:
                print(f"\nОсталось времени: {round(remaining, 1)} сек. Очень мало времени!")

            try:
                answer_input = input("Ответ: ").strip()

                if not answer_input:
                    print("Пожалуйста, введите ответ!")
                    continue

                user_answer = float(answer_input)
                elapsed_time = time() - start_time

                if abs(user_answer - correct_answer) < 0.05:
                    print(f"Правильно! Вы справились за {round(elapsed_time, 1)} секунд")
                    return True
                else:
                    print(f"Неверно! Вы потратили {round(elapsed_time, 1)} секунд")
                    print(f"Правильный ответ: {correct_answer}")
                    return False

            except ValueError:
                print("Пожалуйста, введите число!")
                continue
            except KeyboardInterrupt:
                print("\n\nРешение отменено пользователем.")
                return False

    def _puzzle_quadratic_equation(self):
        """
        Третья головоломка: квадратное уравнение.

        Returns:
            bool: True если решено вовремя и правильно, иначе False
        """
        # Генерируем случайные коэффициенты для уравнения (a - b)² = 0
        a = randint(1, 5)
        b = randint(1, 5)

        # Правильный ответ: x = b/a (так как (a - b)² = 0 => a = b => x = b/a = 1)
        # Но в нашем представлении уравнения это x = b/a
        correct_answer = round((b / a), 1)

        print(f"\n{'=' * 40}")
        print("ГОЛОВОЛОМКА 3: Квадратное уравнение")
        print(f"{'=' * 40}")
        print(f"Уравнение: {a ** 2}x² - {2 * a * b}x + {b ** 2} = 0")
        print("Подсказка: Это квадрат разности (a² - 2ab + b²) = (a - b)²")
        print(f"Время: 35 секунд")
        print("Введите ответ (округлите до десятых):")

        start_time = time()
        time_limit = 35

        while True:
            elapsed_time = time() - start_time
            if elapsed_time > time_limit:
                print(f"\nВремя вышло! Вы потратили {round(elapsed_time, 1)} секунд")
                print(f"Правильный ответ был: {correct_answer}")
                print("Напоминание: (a - b)² = 0 значит a = b")
                return False

            remaining = time_limit - elapsed_time
            if remaining < 10:
                print(f"\nОсталось времени: {round(remaining, 1)} секунд")

            try:
                answer_input = input("Ответ: ").strip()

                if not answer_input:
                    print("Пожалуйста, введите ответ!")
                    continue

                user_answer = float(answer_input)
                elapsed_time = time() - start_time

                if abs(user_answer - correct_answer) < 0.05:
                    print(f"Правильно! Вы справились за {round(elapsed_time, 1)} секунд")
                    print("Отличное понимание алгебры!")
                    return True
                else:
                    print(f"Неверно! Вы потратили {round(elapsed_time, 1)} секунд")
                    print(f"Правильный ответ: {correct_answer}")
                    print("Напоминание: (a - b)² = 0 значит a = b, поэтому x = b/a")
                    return False

            except ValueError:
                print("Пожалуйста, введите число!")
                continue
            except KeyboardInterrupt:
                print("\n\nРешение отменено пользователем.")
                return False
