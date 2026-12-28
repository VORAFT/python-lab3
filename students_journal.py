# Базова програма (Завдання 1) — облік оцінок учнів
# Автор базової версії (тімлід): Володимир
#
# TODO (завдання для удосконалення командою):
# 1. Реалізувати add_grade(students, key, new_grade) — додавання нової оцінки наявному учню.
# 2. Реалізувати student_average(students, key) — середній бал учня або всього класу.
# 3. Реалізувати filter_by_average(students, min_avg) — відбір учнів із середнім балом >= min_avg.
# 4. (Для тімліда) Додати обробку помилок у базові функції та валідацію введення оцінок (1-12).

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
    for i in students:
        print("Оцінки", i, "-", students[i])


def add(students, key, grade):
    """Додавання нового запису до словника."""
    students[key] = grade
    print("Додано", key, ".")


def Del(students, key):
    """Видалення запису зі словника."""
    del students[key]
    print("Видалено", key, ".")


def print_sort(students):
    """Перегляд вмісту словника за відсортованими ключами."""
    sorted_students = {k: students[k] for k in sorted(students)}
    print("Відсортований словник:")
    for i in sorted_students:
        print("Оцінки", i, "-", sorted_students[i])


def find_max_sum(students):
    """Визначення учня з найбільшою сумою оцінок."""
    best = max(students, key=lambda name: sum(students[name]))
    print(f"Найбільша сума оцінок: {best} ({sum(students[best])} балів)")


def find_min_sum(students):
    """Визначення учня з найменшою сумою оцінок."""
    worst = min(students, key=lambda name: sum(students[name]))
    print(f"Найменша сума оцінок: {worst} ({sum(students[worst])} балів)")


def main():
    while True:
        print("\nЯкщо ви бажаєте виведення усіх значень словника, тоді натисніть -> 1 <-")
        print("Якщо ви бажаєте додати новий запис до словника, тоді натисніть -> 2 <-")
        print("Якщо ви бажаєте видалення запису із словника, тоді натисніть -> 3 <-")
        print("Якщо ви бажаєте перегляд вмісту словника за відсортованими ключами, тоді натисніть -> 4 <-")
        print("Якщо ви бажаєте визначити учня з найбільшою сумою оцінок, тоді натисніть -> 5 <-")
        print("Якщо ви бажаєте визначити учня з найменшою сумою оцінок, тоді натисніть -> 6 <-")
        print("Якщо ви бажаєте вийти з програми, тоді натисніть -> 0 <-")

        choice = input("Введіть пункт меню: ").strip()

        if choice == "1":
            Print(students)
        elif choice == "2":
            name = input("Введіть ім'я та прізвище учня (через '_'): ").strip()
            raw_grades = input("Введіть оцінки через пробіл: ").split()
            grades = [int(x) for x in raw_grades]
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
        elif choice == "0":
            print("Роботу програми завершено.")
            break
        else:
            print("Невірний пункт меню! Введіть число від 0 до 6.")


if __name__ == "__main__":
    main()
