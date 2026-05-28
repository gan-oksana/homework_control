


print("Our tasks:\n"
      "1 - class Soda\n"
      "2 - class Math\n"
      "3 - class Car")


chosen_task = input("Choose task number: ")

if chosen_task == "1":

    class Soda:
        def __init__(self, flavor=None):
            self.flavor = flavor

        def __str__(self):
            if self.flavor:
                return f"У вас газировка с {self.flavor} вкусом"
            else:
                return "У вас обычная газировка"


    soda1 = Soda("яблочным")
    print(soda1)


elif chosen_task == "2":

    class Math:
        def addition(self, a, b):
            result = a + b
            print(f"Результат сложения: {result}")

        def subtraction(self, a, b):
            result = a - b
            print(f"Результат вычитания: {result}")

        def multiplication(self, a, b):
            result = a * b
            print(f"Результат умножения: {result}")

        def division(self, a, b):
            if b == 0:
                print("Ошибка: деление на ноль!")
            else:
                result = a / b
                print(f"Результат деления: {result}")


    math_instance = Math()

    math_instance.addition(5, 2)
    math_instance.subtraction(10, 4)
    math_instance.multiplication(6, 7)
    math_instance.division(8, 2)
    math_instance.division(8, 0)


elif chosen_task == "3":

    class Car:
        def __init__(self, color, car_type, year):
            self.color = color
            self.type = car_type
            self.year = year

        def start(self):
            print("Автомобиль заведён")

        def stop(self):
            print("Автомобиль заглушен")

        def display_info(self):
            print(f"Машина: Цвет - {self.color}, Тип - {self.type}, Год выпуска - {self.year}")


    car = Car("синий", "внедорожник", 2018)
    car.start()
    car.display_info()
    car.stop()