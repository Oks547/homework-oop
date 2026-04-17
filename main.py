class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer (Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # {'course': [grades]}
        
    def average_grade(self):
        """Возвращает среднюю оценку за лекции"""
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self.average_grade()
        return f"Имя: {self.name}\nФaмилия: {self.surname}\nСредняя оценка за лекции: {avg:.1f}"

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() >= other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        """Метод выставления оценки студенту за ДЗ"""
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФaмилия: {self.surname}"


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecturer(self, lecturer, course, grade):
        """Студент выставляет оценку лектору"""
        if (isinstance(lecturer, Lecturer) and 
            course in self.courses_in_progress and
            course in lecturer.courses_attached and 
            0 < grade <= 10):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_grade(self):
        """Возвращает среднюю оценку за ДЗ"""
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self.average_grade()
        courses_progress = ', '.join(self.courses_in_progress)
        finished = ', '.join(self.finished_courses) if self.finished_courses else 'Нет'
        return (f"Имя: {self.name}\nФaмилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg:.1f}\n"
                f"Курсы в процессе изучения: {courses_progress}\n"
                f"Завершенные курсы: {finished}")

    def __lt__(self, other):
        if not isinstance(other,Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other,Student):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __gt__(self, other):
        if not isinstance(other,Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()
    
    def __ge__(self, other):
        if not isinstance(other,Student):
            return NotImplemented
        return self.average_grade() >= other.average_grade()

    def __eq__(self, other):
        if not isinstance(other,Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()


# Функция для подсчета средней оценки за ДЗ по всем студентам на курсе
def average_hw_grade(students, course_name):
    """Принимает список студентов и название курса"""
    total = 0
    count = 0
    for student in students:
        if course_name in student.grades:
            total += sum(student.grades[course_name])
            count += len(student.grades[course_name])
    if count == 0:
        return 0
    return total / count


# Функция для подсчета средней оценки за лекции всех лекторов на курсе
def average_lecturer_grade(lecturers, course_name):
    """Принимает список лекторов и название курса"""
    total = 0
    count = 0
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            total += sum(lecturer.grades[course_name])
            count += len(lecturer.grades[course_name])
    if count == 0:
        return 0
    return total / count

# ==========ПОЛЕВЫЕ ИСПЫТАНИЯ==========
if __name__ == "__main__":
    # Создаем объекты
    lecturer1 = Lecturer("Иван", "Иванов")
    lecturer1.courses_attached = ["Python", "Java"]

    lecturer2 = Lecturer("Петр", "Петров")
    lecturer2.courses_attached = ["Python", "C++"]

    reviewer1 = Reviewer("Анна", "Сидорова")
    reviewer1.courses_attached = ["Python", "Java"]

    reviewer2 = Reviewer("Сергей", "Смирнов")
    reviewer2.courses_attached = ["Python", "C++"]

    student1 = Student("Ольга", "Анехина", "Ж")
    student1.courses_in_progress = ["Python", "Java"]
    student1.finished_courses = ["Введение в программирование"]

    student2 = Student("Алексей", "Кузнецов", "M")
    student2.courses_in_progress = ["Python", "C++"]
    student2.finished_courses = ["Основы алгоритмов"]

    # Оценки студентов лекторам
    student1.rate_lecturer(lecturer1, "Python", 9)
    student1.rate_lecturer(lecturer1, "Java", 8)
    student2.rate_lecturer(lecturer1, "Python", 10)
    student2.rate_lecturer(lecturer1, "Python", 7)
    student2.rate_lecturer(lecturer2, "C++", 9)

    # Оценки ревьюеров студентам
    reviewer1.rate_hw(student1, "Python", 8)
    reviewer1.rate_hw(student1, "Java", 9)
    reviewer2.rate_hw(student2, "Python", 7)
    reviewer2.rate_hw(student2, "C++", 9)

    # Проверка __str__
    print("=== Проверка __str__ ===")
    print(reviewer1)
    print()
    print(lecturer1)
    print()
    print(student1)
    print()

    # Сравнение лекторов
    print("=== Сравнение лекторов ===")
    print(f"Иванов > Петров: {lecturer1 > lecturer2}")
    print(f"Иванов < Петров: {lecturer1 < lecturer2}")
    print()

    # Сравнение студентов
    print("=== Сравнение студентов ===")
    print(f"Анехина > Кузнецов: {student1 > student2}")
    print(f"Анехина < Кузнецов: {student1 < student2}")
    print()

    # Средние оценки по курсам
    print("=== Средние оценки по курсам ===")
    students_list = [student1, student2]
    lecturers_list = [lecturer1, lecturer2]

    print(f"Средняя оценка за ДЗ по курсу Python: {average_hw_grade(students_list, 'Python'): .1f}")
    print(f"Средняя оценка за ДЗ по курсу Java: {average_hw_grade(students_list, 'Java'): .1f}")
    print(f"Средняя оценка за лекции по курсу Python: {average_lecturer_grade(lecturers_list, 'Python'): .1f}")
    print(f"Средняя оценка за лекции по курсу C++: {average_lecturer_grade(lecturers_list, 'C++'):.1f}")
    
    
