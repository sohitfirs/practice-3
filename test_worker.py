import unittest
import datetime
from worker import Worker
from unittest.mock import patch


class TestWorker(unittest.TestCase):

    def setUp(self):
        """Создание тестового объекта перед каждым тестом"""
        self.worker = Worker(
            _number=1,
            _name=["Иванов", "И.И."],
            _position="инженер",
            _salary=50000.0,
            _year=2015
        )

    # Тест инициализации 

    def test_initialization_values(self):
        """Проверка корректной инициализации атрибутов"""
        self.assertEqual(self.worker.number, 1)
        self.assertEqual(self.worker.name, ["Иванов", "И.И."])
        self.assertEqual(self.worker.position, "инженер")
        self.assertEqual(self.worker.salary, 50000.0)
        self.assertEqual(self.worker.year, 2015)

    # Тест расчёта стажа

    def test_get_experience(self):
        """Корректность вычисления стажа"""
        current_year = datetime.datetime.now().year
        self.assertEqual(
            self.worker.get_experience(),
            current_year - 2015
        )

    def test_experience_zero(self):
        """Стаж равен нулю, если год приёма — текущий"""
        current_year = datetime.datetime.now().year
        worker = Worker(2, ["Петров", "П.П."], "стажёр", 20000.0, current_year)
        self.assertEqual(worker.get_experience(), 0)

    # Тесты метода experience_more_than 

    def test_experience_more_than_true(self):
        self.assertTrue(self.worker.experience_more_than(5))

    def test_experience_more_than_false(self):
        self.assertFalse(self.worker.experience_more_than(50))

    # Тесты изменения данных

    @patch("worker.Worker.input_salary", return_value=60000.0)
    def test_set_salary(self, mock_salary):
        """Изменение зарплаты через set_salary"""
        self.worker.set_salary()
        self.assertEqual(self.worker.salary, 60000.0)

    @patch("worker.Worker.input_position", return_value="ведущий инженер")
    def test_set_position(self, mock_position):
        """Изменение должности через set_position"""
        self.worker.set_position()
        self.assertEqual(self.worker.position, "ведущий инженер")

    @patch("worker.Worker.input_year", return_value=2020)
    def test_set_year(self, mock_year):
        """Изменение года приёма через set_year"""
        self.worker.set_year()
        self.assertEqual(self.worker.year, 2020)

    @patch("worker.Worker.input_name", return_value=["Сидоров", "С.С."])
    def test_set_name(self, mock_name):
        """Изменение имени через set_name"""
        self.worker.set_name()
        self.assertEqual(self.worker.name, ["Сидоров", "С.С."])

    # Тесты типов данных

    def test_salary_type(self):
        self.assertIsInstance(self.worker.salary, float)

    def test_year_type(self):
        self.assertIsInstance(self.worker.year, int)

if __name__ == "__main__":
    unittest.main()