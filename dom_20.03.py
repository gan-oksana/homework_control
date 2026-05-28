import math


print("Our tasks:\n"
      "1 - class Sphere\n"
      "2 - class SuperStr")

chosen_task = input("Choose task number: ")

if chosen_task == "1":

    class Sphere:
        def __init__(self, radius=1, x=0, y=0, z=0):
            self.radius = radius
            self.center = (x, y, z)

        def get_volume(self):
            return (4/3) * math.pi * self.radius ** 3

        def get_square(self):
            return 4 * math.pi * self.radius ** 2

        def get_radius(self):
            return self.radius

        def get_center(self):
            return self.center

        def set_radius(self, radius):
            self.radius = radius

        def set_center(self, x, y, z):
            self.center = (x, y, z)

        def is_point_inside(self, x, y, z):
            center_x, center_y, center_z = self.center
            distance_squared = (x - center_x) ** 2 + (y - center_y) ** 2 + (z - center_z) ** 2
            return distance_squared < self.radius ** 2

    sphere = Sphere()
    print("Объем сферы:", sphere.get_volume())
    print("Площадь поверхности сферы:", sphere.get_square())
    print("Радиус сферы:", sphere.get_radius())
    print("Центр сферы:", sphere.get_center())

    sphere.set_radius(3)
    sphere.set_center(1, 1, 1)
    print("Новый радиус сферы:", sphere.get_radius())
    print("Новый центр сферы:", sphere.get_center())

    point_inside = sphere.is_point_inside(2, 2, 2)
    print("Точка (2, 2, 2) внутри сферы:", point_inside)

elif chosen_task == "2":

    class SuperStr(str):
        def is_repeatance(self, s: str) -> bool:
            if not self:
                return False
            if not s:
                return False

            n = len(s)
            m = len(self)

            if m % n != 0:
                return False

            k = m // n
            if s * k == self:
                return True
            return False

        def is_palindrom(self) -> bool:
            s = self
            if s == "":
                return True
            s_lower = s.lower()
            return s_lower == s_lower[::-1]


    print(SuperStr("aba").is_palindrom())
    print(SuperStr("abab").is_repeatance("ab"))
    print(SuperStr("abc").is_repeatance("ab"))
    print(SuperStr("").is_palindrom())
    print(SuperStr("aaa").is_repeatance("a"))