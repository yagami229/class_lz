from octagon import Octagon


octagon = Octagon(10)


print("Радиус описанной окружности:", octagon.circumscribed_circle_rad())
print("Площадь описанной окружности:", octagon.circumscribed_circle_square())
print("Радиус вписанной окружности:", octagon.inscribed_circle_rad())
print("Площадь вписанной окружности:", octagon.inscribed_circle_square())
print("Площадь октагона:", octagon.square())
print("Периметр октагона:", octagon.perimeter())