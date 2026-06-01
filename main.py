
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects

        # Тут будемо зберігати предмети, які реально призначили цьому викладачу
        self.assigned_subjects = set()


def create_schedule(subjects, teachers):
    # Копіюємо множину предметів, які ще потрібно покрити
    uncovered_subjects = set(subjects)

    # Сюди будемо додавати викладачів, яких обрав алгоритм
    schedule = []

    # Копіюємо список викладачів, щоб не змінювати оригінальний список
    available_teachers = teachers.copy()

    # Поки залишаються непокриті предмети
    while uncovered_subjects:
        best_teacher = None
        best_subjects = set()

        # Перебираємо всіх доступних викладачів
        for teacher in available_teachers:
            # Знаходимо предмети, які цей викладач може покрити
            # саме серед тих, які ще не покриті
            subjects_to_cover = teacher.can_teach_subjects & uncovered_subjects

            # Якщо викладач не покриває жодного нового предмета — пропускаємо його
            if not subjects_to_cover:
                continue

            # Обираємо викладача, який покриває найбільше непокритих предметів.
            # Якщо кількість однакова — обираємо молодшого за віком.
            if (
                len(subjects_to_cover) > len(best_subjects)
                or (
                    len(subjects_to_cover) == len(best_subjects)
                    and best_teacher is not None
                    and teacher.age < best_teacher.age
                )
                or best_teacher is None
            ):
                best_teacher = teacher
                best_subjects = subjects_to_cover

        # Якщо не знайшли викладача, який може покрити хоча б один предмет,
        # значить неможливо покрити всі предмети
        if best_teacher is None:
            return None

        # Призначаємо обраному викладачу знайдені предмети
        best_teacher.assigned_subjects = best_subjects

        # Додаємо викладача до розкладу
        schedule.append(best_teacher)

        # Видаляємо покриті предмети з множини непокритих
        uncovered_subjects -= best_subjects

        # Видаляємо викладача зі списку доступних,
        # щоб не призначати його повторно
        available_teachers.remove(best_teacher)

    # Повертаємо готовий розклад
    return schedule


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    # Створення списку викладачів
    teachers = [
        Teacher(
            'Олександр',
            'Іваненко',
            45,
            'o.ivanenko@example.com',
            {'Математика', 'Фізика'}
        ),
        Teacher(
            'Марія',
            'Петренко',
            38,
            'm.petrenko@example.com',
            {'Хімія'}
        ),
        Teacher(
            'Сергій',
            'Коваленко',
            50,
            's.kovalenko@example.com',
            {'Інформатика', 'Математика'}
        ),
        Teacher(
            'Наталія',
            'Шевченко',
            29,
            'n.shevchenko@example.com',
            {'Біологія', 'Хімія'}
        ),
        Teacher(
            'Дмитро',
            'Бондаренко',
            35,
            'd.bondarenko@example.com',
            {'Фізика', 'Інформатика'}
        ),
        Teacher(
            'Олена',
            'Гриценко',
            42,
            'o.grytsenko@example.com',
            {'Біологія'}
        ),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")

        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")