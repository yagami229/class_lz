import math
import matplotlib.pyplot as plt
import numpy as np

side_length = 10

class Octagon:
    def __init__(self, side_length):
        self.side = side_length
        self.angle = 135  
        self.k = 1 + math.sqrt(2) 

    def circumscribed_circle_rad(self):
        "Радиус описанной окружности"
        return self.side/ (2 * math.sin(math.pi / 8))  
    
    def circumscribed_circle_square(self):
        "Площадь описанной окружности"
        r = self.circumscribed_circle_rad()
        return math.pi * r**2
    
    def inscribed_circle_rad(self):
        "Радиус вписанной окружности"
        return self.side/(2 * math.tan(math.pi / 8))  
    
    def inscribed_circle_square(self):
        "Площадь вписанной окружности"
        r = self.inscribed_circle_rad()
        return math.pi * r**2
    
    def square(self):
        "Площадь октагона"
        return 2*self.side**2*(1 + math.sqrt(2))
    
    def perimeter(self):
        "Периметр октагона"
        return self.side * 8


    def grafic(self):
        R = self.side/2 * (4 + 2 * (2)**0.5)**0.5
        angles = np.linspace(0, 2 * math.pi, 9) + math.pi/8
        r = self.side/2 * (1 + (2)**0.5)
        circle_angles = np.linspace(0, 2 * math.pi, 100)

        x = R * np.cos(angles)
        y = R * np.sin(angles)

        plt.figure(figsize=(8, 8))

        plt.plot(R * np.cos(circle_angles), R * np.sin(circle_angles), lw = 2, color = 'red')
            
        plt.plot(r * np.cos(circle_angles), r * np.sin(circle_angles), lw = 2, color = 'blue')
        plt.plot(x, y, lw = 4, color = 'purple') 

        plt.show()

    Octagon(side_length).grafic()

