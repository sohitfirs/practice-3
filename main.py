from worker import Worker

def main():
    workers = []

    while True:
        try:
            n = int(input("Введите количество заполняемых сотрудников: "))
            if n > 0:
                break
            raise
        except:
            print("Ошибка: введите положительное, целое число.")

    for i in range(n):
        print(f"\nСотрудник №{i+1}")

        number = i+1
        name = Worker.input_name()
        position = Worker.input_position()
        salary = Worker.input_salary()
        year = Worker.input_year()

        worker = Worker(number, name, position, salary, year)
        workers.append(worker)

    workers[0].set_name()
    workers[0].set_position()
    workers[0].set_salary()
    workers[0].set_year()

    exp = int(input("\nВведите минимальный стаж: "))
    
    found = False
    print("\nСотрудники со стажем больше указанного:")

    for w in workers:
        if w.experience_more_than(exp):
            print(f"{w.name[0].title()}")
            found = True

    if not found:
        print("Нет сотрудников, чей стаж превышает указанный.")

if __name__ == "__main__":
    main()
