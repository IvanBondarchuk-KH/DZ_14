class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course
    
    def show_info(self):
        print(f'Студент: {self.name} | Вік: {self.age} | Курс: {self.course}')

    def change_course(self, new_course):
        self.course = new_course
        print(f'Курс студента {self.name} змінено на {self.course}')
    
student1 = Student("Олег", 60, 2)
student2 = Student('Лілія', 41, 1)

student1.show_info()
student1.change_course(3)
student1.show_info()
student2.show_info()

class Task:
    def __init__(self, title, completed = False):
        self.title = title
        self.completed = completed
    
    def mark_done(self):
        self.completed = True
        print(f'Завдання "{self.title}" виконано!')
    
task = Task("Вивчити ООП")
print(f"Завдання: {task.title} | Виконано: {task.completed}")

tasks = [
    Task("Вивчити Python"),
    Task("Написати програму"),
    Task("Протестувати код")
]

tasks[1].mark_done()

print("Список завдань:")

for task in tasks:
    status = "Виконано" if task.completed else "Не виконано"
    print(f"- {task.title}: {status}")

class Event:
    def __init__(self, title, date, description = 'Без опису'):
        self.title = title
        self.date = date
        self.description = description
    
    def show_details(self):
        print(f'Подія: {self.title} | Дата: {self.date} | Опис: {self.description}')

    def reschedule(self, new_date):
        self.date = new_date
        print(f'Подія "{self.title}" перенесена на {self.date}')
    
    def update_description(self, new_description):
        self.description = new_description
        print(f'Опис події "{self.title}" оновлено.')

event = Event("Конференція", "2026-09-15")
event.show_details()
event.reschedule("2026-10-01")
event.update_description("Щорічна технічна конференція.")
event.show_details()