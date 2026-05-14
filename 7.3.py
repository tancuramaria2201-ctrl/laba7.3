from math import gcd
class RationalError(ZeroDivisionError):
    def __init__(self,
                 message="Знаменник не може дорівнювати нулю"):
        super().__init__(message)
class RationalValueError(ValueError):
    def __init__(self,
                 message="Некоректні дані"):
        super().__init__(message)
class Rational:
    def __init__(self, numerator, denominator=1):
        if denominator == 0:
            raise RationalError()
        self.numerator = numerator
        self.denominator = denominator
        self.reduce()
    def reduce(self):
        d = gcd(self.numerator, self.denominator)
        self.numerator //= d
        self.denominator //= d
        if self.denominator < 0:
            self.numerator *= -1
            self.denominator *= -1
    def __add__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if not isinstance(other, Rational):
            raise RationalValueError(
                "Додавати можна тільки Rational"
            )
        num = (self.numerator * other.denominator +
               other.numerator * self.denominator)
        den = self.denominator * other.denominator
        return Rational(num, den)
    def __str__(self):
        return f"{self.numerator}/{self.denominator}"
class RationalList:
    def __init__(self):
        self.data = []
    def __getitem__(self, index):
        return self.data[index]
    def __setitem__(self, index, value):
        if not isinstance(value, Rational):
            raise RationalValueError(
                "У список можна записувати "
                "тільки Rational"
            )
        self.data[index] = value
    def __len__(self):
        return len(self.data)
    def append(self, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise RationalValueError(
                "Некоректні дані для списку"
            )
        self.data.append(value)
    def __add__(self, other):
        result = RationalList()
        for item in self.data:
            result.append(item)
        if isinstance(other, RationalList):
            for item in other.data:
                result.append(item)
        elif isinstance(other, Rational):
            result.append(other)
        elif isinstance(other, int):
            result.append(Rational(other))
        else:
            raise RationalValueError()
        return result
    def __iadd__(self, other):
        if isinstance(other, RationalList):
            for item in other.data:
                self.append(item)
        elif isinstance(other, Rational):
            self.append(other)
        elif isinstance(other, int):
            self.append(Rational(other))
        else:
            raise RationalValueError()
        return self
    def show(self):
        for item in self.data:
            print(item)
if __name__ == "__main__":
    try:
        r1 = Rational(1, 2)
        r2 = Rational(3, 4)
        rl1 = RationalList()
        rl1.append(r1)
        rl1.append(r2)
        print("Список 1:")
        rl1.show()
        print()
        rl2 = RationalList()
        rl2.append(Rational(5, 6))
        print("Список 2:")
        rl2.show()
        print()
        rl3 = rl1 + rl2
        print("Після + :")
        rl3.show()
        print()
        rl1 += Rational(7, 8)
        print("Після += :")
        rl1.show()
        print()
        print("Кількість елементів:")
        print(len(rl1))
        print()
        print("Елемент [0]:")
        print(rl1[0])
        print()
        rl1.append("abc")
    except RationalError as e:
        print("RationalError:", e)
    except RationalValueError as e:
        print("RationalValueError:", e)