# Програма для обліку та аналізу оцінок учнів
# Учасники команди: Володимир (тімлід), Каріна (учасниця)
#
# Виконані завдання:
# 1. [Каріна] add_grade(students, key, new_grade) — додавання нової оцінки наявному учню.
# 2. [Каріна] student_average(students, key) — середній бал учня або всього класу.
# 3. [Каріна] filter_by_average(students, min_avg) — відбір учнів із середнім балом >= min_avg.
# 4. [Володимир] Обробка помилок у базових функціях та валідація введення оцінок (1-12).

students = {
    "Vitaly_Prykhodko": [12, 10, 9, 10, 5, 7, 8, 5, 12, 10],
    "Dmytro_Kropyvnytskyi": [12, 10, 9, 5, 6, 7, 4, 3, 12, 4],
    "Mykhailo_Romanenko": [12, 3, 4, 6, 5, 5, 3, 7, 5, 4],
    "Maxim_Deryzemlya": [12, 4, 10, 7, 5, 8, 3, 3, 5, 7],
    "Victoria_Zhuk": [10, 10, 10, 9, 10, 9, 10, 8, 7, 12],
    "Andriy_Kuryanov": [5, 6, 7, 5, 4, 7, 5, 4, 4, 8],
    "Oksana_Dubovets": [7, 8, 5, 8, 8, 9, 8, 7, 7, 10],
}


def Print(students):
    """Виведення всіх учнів та їхніх оцінок."""
    if not students:
        print("Словник порожній.")
        return
    for i in students:
        print("Оцінки", i, "-", students[i])


def add(students, key, grade):
    """Додавання нового запису до словника з валідацією."""
    if not key:
        print("Помилка: ім'я учня не може бути порожнім.")
        return
    if key in students:
        print(f"Помилка: учень '{key}' вже існує. Для додавання оцінки скористайтесь пунктом 7.")
        return
    if not grade:
        print("Помилка: потрібно ввести хоча б одну оцінку.")
        return
    if any(not isinstance(g, int) or isinstance(g, bool) or not (1 <= g <= 12) for g in grade):
        print("Помилка: усі оцінки мають бути цілими числами від 1 до 12.")
        return
    students[key] = grade
    print("Додано", key, ".")


def Del(students, key):
    """Видалення запису зі словника з перевіркою наявності ключа."""
    if key not in students:
        print(f"Помилка: учня '{key}' немає у списку.")
        return
    del students[key]
    print("Видалено", key, ".")


def print_sort(students):
    """Перегляд вмісту словника за відсортованими ключами."""
    if not students:
        print("Словник порожній.")
        return
    sorted_students = {k: students[k] for k in sorted(students)}
    print("Відсортований словник:")
    for i in sorted_students:
        print("Оцінки", i, "-", sorted_students[i])


def find_max_sum(students):
    """Визначення учня з найбільшою сумою оцінок."""
    if not students:
        print("Словник порожній.")
        return
    best = max(students, key=lambda name: sum(students[name]))
    print(f"Найбільша сума оцінок: {best} ({sum(students[best])} балів)")


def find_min_sum(students):
    """Визначення учня з найменшою сумою оцінок."""
    if not students:
        print("Словник порожній.")
        return
    worst = min(students, key=lambda name: sum(students[name]))
    print(f"Найменша сума оцінок: {worst} ({sum(students[worst])} балів)")


def add_grade(students, key, new_grade):
    """Додає одну нову оцінку (1-12) до списку оцінок наявного учня."""
    if key not in students:
        print(f"Помилка: учня '{key}' немає у списку.")
        return
    if not isinstance(new_grade, int) or isinstance(new_grade, bool) or not (1 <= new_grade <= 12):
        print("Помилка: оцінка має бути цілим числом від 1 до 12.")
        return
    students[key].append(new_grade)
    print(f"Оцінку {new_grade} додано для {key}. Поточні оцінки: {students[key]}")


def student_average(students, key):
    """Обчислює середній бал вибраного учня (або всього класу, якщо key=None)."""
    if not students:
        print("Словник порожній.")
        return
    if key is None:
        all_grades = [g for grades in students.values() for g in grades]
        if not all_grades:
            print("У журналі ще немає жодної оцінки.")
            return
        print(f"Середній бал усього класу: {sum(all_grades) / len(all_grades):.2f}")
        return
    if key not in students:
        print(f"Помилка: учня '{key}' не знайдено.")
        return
    grades = students[key]
    if not grades:
        print(f"В учня '{key}' ще немає оцінок.")
        return
    avg = sum(grades) / len(grades)
    print(f"Середній бал {key}: {avg:.2f}")


def filter_by_average(students, min_avg):
    """Виводить учнів, чий середній бал не нижчий за заданий поріг."""
    if not (1 <= min_avg <= 12):
        print("Помилка: поріг середнього бала має бути в межах від 1 до 12.")
        return
    matched = []
    for name, grades in students.items():
        if not grades:
            continue
        avg = sum(grades) / len(grades)
        if avg >= min_avg:
            matched.append((name, avg))
    if not matched:
        print(f"Немає учнів із середнім балом >= {min_avg:.2f}.")
        return
    print(f"Учні із середнім балом >= {min_avg:.2f}:")
    for name, avg in sorted(matched, key=lambda item: item[1], reverse=True):
        print(f"- {name}: {avg:.2f}")


def main():
    while True:
        print("\nЯкщо ви бажаєте виведення усіх значень словника, тоді натисніть -> 1 <-")
        print("Якщо ви бажаєте добавити новий запис до словника, тоді натисніть -> 2 <-")
        print("Якщо ви бажаєте видалення запису із словника, тоді натисніть -> 3 <-")
        print("Якщо ви бажаєте перегляд вмісту словника за відсортованими ключами, тоді натисніть -> 4 <-")
        print("Якщо ви бажаєте визначити учня з найбільшою сумою оцінок, тоді натисніть -> 5 <-")
        print("Якщо ви бажаєте визначити учня з найменшою сумою оцінок, тоді натисніть -> 6 <-")
        print("Якщо ви бажаєте додати оцінку наявному учню, тоді натисніть -> 7 <-")
        print("Якщо ви бажаєте обчислити середній бал учня або класу, тоді натисніть -> 8 <-")
        print("Якщо ви бажаєте відфільтрувати учнів за середнім балом, тоді натисніть -> 9 <-")
        print("Якщо ви бажаєте вийти з програми, тоді натисніть -> 0 <-")

        choice = input("Введіть пункт меню: ").strip()

        if choice == "1":
            Print(students)
        elif choice == "2":
            name = input("Введіть ім'я та прізвище учня (через '_'): ").strip()
            raw_grades = input("Введіть оцінки через пробіл: ").split()
            try:
                grades = [int(x) for x in raw_grades]
            except ValueError:
                print("Помилка: усі оцінки мають бути цілими числами.")
                continue
            add(students, name, grades)
        elif choice == "3":
            name = input("Введіть ім'я та прізвище учня для видалення: ").strip()
            Del(students, name)
        elif choice == "4":
            print_sort(students)
        elif choice == "5":
            find_max_sum(students)
        elif choice == "6":
            find_min_sum(students)
        elif choice == "7":
            name = input("Введіть ім'я та прізвище учня: ").strip()
            try:
                grade = int(input("Введіть нову оцінку (1-12): "))
                add_grade(students, name, grade)
            except ValueError:
                print("Помилка: оцінка має бути цілим числом.")
        elif choice == "8":
            name = input("Введіть ім'я учня (або Enter для середнього по класу): ").strip() or None
            student_average(students, name)
        elif choice == "9":
            try:
                min_avg = float(input("Введіть мінімальний середній бал (1-12): "))
                filter_by_average(students, min_avg)
            except ValueError:
                print("Помилка: потрібно ввести число.")
        elif choice == "0":
            print("Роботу програми завершено.")
            break
        else:
            print("Невірний пункт меню! Введіть число від 0 до 9.")


if __name__ == "__main__":
    main()
