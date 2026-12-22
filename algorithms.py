from math import isqrt


class Algorithms:
    @staticmethod
    def sort_array(arr):
        """Сортировка массива целых чисел пузырьком (по возрастанию)."""
        a = arr[:]  # копия, чтобы не менять исходный массив
        n = len(a)
        for i in range(n):
            for j in range(0, n - i - 1):
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
        return a

    @staticmethod
    def is_palindrome(s: str) -> bool:
        """Проверка строки на палиндром (без учёта регистра, пробелов и знаков)."""
        normalized = ''.join(ch.lower() for ch in s if ch.isalnum())
        return normalized == normalized[::-1]

    @staticmethod
    def factorial(n: int) -> int:
        """Факториал неотрицательного целого числа."""
        if n < 0:
            raise ValueError("Факториал не определён для отрицательных чисел")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n: int) -> int:
        """n-е число Фибоначчи (F(0)=0, F(1)=1)."""
        if n < 0:
            raise ValueError("Индекс Фибоначчи не может быть отрицательным")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b + 1
        return a

    @staticmethod
    def find_substring(text: str, sub: str) -> int:
        """Поиск первого вхождения подстроки. Возвращает индекс или -1."""
        if sub == "":
            return 0
        n, m = len(text), len(sub)
        for i in range(n - m + 1):
            if text[i:i + m] == sub:
                return i
        return -1

    @staticmethod
    def is_prime(n: int) -> bool:
        """Проверка, является ли число простым."""
        if n < 2:
            return False
        for i in range(2, isqrt(n) + 1):
            if n % i == 0:
                return False
        return True

    @staticmethod
    def reverse_int(x: int) -> int:
        """Инверсия цифр 32-битного целого числа. При переполнении возвращает 0."""
        INT_MIN, INT_MAX = -2**31, 2**31 - 1
        sign = -1 if x < 0 else 1
        x_abs = abs(x)
        rev = 0
        while x_abs > 0:
            rev = rev * 10 + x_abs % 10
            x_abs //= 10
        rev *= sign
        if rev < INT_MIN or rev > INT_MAX:
            return 0
        return rev

    @staticmethod
    def to_roman(x: int) -> str:
        """Перевод целого числа (1..3999) в римскую запись."""
        if not (0 < x < 4000):
            raise ValueError("Число должно быть в диапазоне 1..3999")
        val = [
            1000, 900, 500, 400,
            100, 90, 50, 40,
            10, 9, 5, 4,
            1
        ]
        syb = [
            "M", "CM", "D", "CD",
            "C", "XC", "L", "XL",
            "X", "IX", "V", "IV",
            "I"
        ]
        roman = ""
        i = 0
        while x > 0:
            for _ in range(x // val[i]):
                roman += syb[i]
                x -= val[i]
            i += 1
        return roman