import datetime
import re

class Worker:
    def __init__(self, _number=0, _name="", _position="", _salary=0.0, _year=2000):
        self.number = _number
        self.name = _name
        self.position = _position
        self.salary = _salary
        self.year = _year

    def input_name():
        while True:
            try:
                name = list(input("Введите фамилию и инициалы (Иванов И.И.): ").split())
                if name[0].isalpha() and re.fullmatch(r'[а-яА-Яa-zA-z]\.[а-яА-Яa-zA-z]\.', name[1]):
                    return name
                raise
            except:
                print("Ошибка: введите фамилию и инициалы согласно примеру (Иванов И.И.).")

    def input_position():
        while True:
                position = input("Введите должность: ")

                temp = position.split()
                for i in temp:
                    if i.isalpha():
                        return position
                    elif not set("-/").isdisjoint(i):
                        return position
                    else:
                        print("Ошибка: Введите коректную должность.")
            
         
    def input_salary():
        while True:
            try:
                salary = float(input("Введите зарплату: "))
                if salary > 0:
                    return salary
                raise
            except:
                print("Ошибка: введите положительное число.")

    def input_year():
        while True:
            try:
                year = int(input("Год поступления на работу: "))

                if year > 1970 and year <= datetime.datetime.now().year:   
                    return year
                raise
            except:
                print("Ошибка: Введите корректный год.")

    def set_name(self):
        print(f'Изменение фамилии и инициалов сотрудника №{self.number}')
        name = Worker.input_name()
        self.name = name

    def set_position(self):
        print(f'Изменение должности сотрудника №{self.number}')
        position = Worker.input_position()
        self.position = position

    def set_salary(self):
        print(f'Изменение зарплаты сотрудника №{self.number}')
        salary = Worker.input_salary()
        self.salary = salary

    def set_year(self):
        print(f'Изменение года поступления на работу сотрудника №{self.number}')
        year = Worker.input_year()
        self.year = year

    def show(self):
        print(f"Сотрудник №{self.number}\nФамилия, инициалы: {' '.join(self.name).title()};\nДолжность: {self.position.title()};\nЗарплата: {self.salary};\nГод поступления на работу: {self.year}.")

    def get_experience(self):
        current_year = datetime.datetime.now().year
        return current_year - self.year

    def experience_more_than(self, value):
        return self.get_experience() >= value
    
    def __del__(self):
        print("Деструктор вызван.")