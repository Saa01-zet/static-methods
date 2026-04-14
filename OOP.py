# Задание 1
class Fraction:
    count = 0

    def __init__(self, numerator, denominator):
        self.numerator = numerator
        self.denominator = denominator
        Fraction.count += 1

    @staticmethod
    def get_count():
        return Fraction.count


# Задание 2
class TemperatureConverter:
    count = 0

    @staticmethod
    def celsius_to_fahrenheit(c):
        TemperatureConverter.count += 1
        return (c * 9 / 5) + 32

    @staticmethod
    def fahrenheit_to_celsius(f):
        TemperatureConverter.count += 1
        return (f - 32) * 5 / 9

    @staticmethod
    def get_count():
        return TemperatureConverter.count


# Задание 3
class LengthConverter:
    count = 0

    @staticmethod
    def cm_to_inches(cm):
        LengthConverter.count += 1
        return cm / 2.54

    @staticmethod
    def inches_to_cm(inches):
        LengthConverter.count += 1
        return inches * 2.54

    @staticmethod
    def m_to_feet(m):
        LengthConverter.count += 1
        return m * 3.28084

    @staticmethod
    def feet_to_m(feet):
        LengthConverter.count += 1
        return feet / 3.28084

    @staticmethod
    def km_to_miles(km):
        LengthConverter.count += 1
        return km / 1.60934

    @staticmethod
    def miles_to_km(miles):
        LengthConverter.count += 1
        return miles * 1.60934

    @staticmethod
    def get_count():
        return LengthConverter.count


# Проверка
f1 = Fraction(1, 2)
f2 = Fraction(3, 4)
f3 = Fraction(5, 6)
print("Создано дробей:", Fraction.get_count())

print("25°C =", TemperatureConverter.celsius_to_fahrenheit(25), "°F")
print("77°F =", TemperatureConverter.fahrenheit_to_celsius(77), "°C")
print("Конвертаций выполнено:", TemperatureConverter.get_count())

print("10 см =", LengthConverter.cm_to_inches(10), "дюймов")
print("5 дюймов =", LengthConverter.inches_to_cm(5), "см")
print("2 м =", LengthConverter.m_to_feet(2), "фута")
print("10 км =", LengthConverter.km_to_miles(10), "миль")
print("Конвертаций выполнено:", LengthConverter.get_count())