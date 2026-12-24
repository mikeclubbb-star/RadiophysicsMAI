from math import pi
from scipy.special import spherical_jn, spherical_yn


class Sphere:
    def __init__(self, diameter):
        self.radius = diameter / 2

    def calculate(self, frequencies, terms=30):
        # NumPy выполняет операции сразу для всех частот.
        # Скорость света в вакууме, м/с
        c = 299_792_458
        wavelength = c / frequencies
        k = 2 * pi / wavelength
        x = k * self.radius

        # В первой итерации нужны функции порядка 0.
        j_prev = spherical_jn(0, x)
        h_prev = j_prev + 1j * spherical_yn(0, x)
        total = 0j

        for n in range(1, terms + 1):
            j = spherical_jn(n, x)
            h = j + 1j * spherical_yn(n, x)

            a = j / h
            b = (x * j_prev - n * j) / (x * h_prev - n * h)
            total += (-1)**n * (n + 0.5) * (b - a)

            # Сохраняем значения для следующего порядка.
            j_prev = j
            h_prev = h

        rcs = wavelength**2 / pi * abs(total)**2
        return wavelength, rcs
