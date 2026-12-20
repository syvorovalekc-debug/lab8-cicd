import unittest
from algorithms import Algorithms


class TestAlgorithms(unittest.TestCase):
    # ---------- 1.1 Сортировка ----------
    def test_sort_array(self):
        self.assertEqual(Algorithms.sort_array([3, 1, 2]), [1, 2, 3])
        self.assertEqual(Algorithms.sort_array([]), [])
        self.assertEqual(Algorithms.sort_array([5, 5, 1]), [1, 5, 5])
        self.assertEqual(Algorithms.sort_array([-1, -3, 2]), [-3, -1, 2])
        self.assertEqual(Algorithms.sort_array([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    # ---------- 1.2 Палиндром ----------
    def test_is_palindrome(self):
        self.assertTrue(Algorithms.is_palindrome("racecar"))
        self.assertFalse(Algorithms.is_palindrome("hello"))
        self.assertTrue(Algorithms.is_palindrome("A man, a plan, a canal: Panama"))
        self.assertTrue(Algorithms.is_palindrome(""))
        self.assertTrue(Algorithms.is_palindrome("12321"))
        self.assertFalse(Algorithms.is_palindrome("12345"))

    # ---------- 1.3 Факториал ----------
    def test_factorial(self):
        self.assertEqual(Algorithms.factorial(0), 1)
        self.assertEqual(Algorithms.factorial(1), 1)
        self.assertEqual(Algorithms.factorial(5), 120)
        self.assertEqual(Algorithms.factorial(10), 3628800)
        with self.assertRaises(ValueError):
            Algorithms.factorial(-1)

    # ---------- 1.4 Фибоначчи ----------
    def test_fibonacci(self):
        self.assertEqual(Algorithms.fibonacci(0), 0)
        self.assertEqual(Algorithms.fibonacci(1), 1)
        self.assertEqual(Algorithms.fibonacci(10), 55)
        self.assertEqual(Algorithms.fibonacci(20), 6765)
        with self.assertRaises(ValueError):
            Algorithms.fibonacci(-5)

    # ---------- 1.5 Поиск подстроки ----------
    def test_find_substring(self):
        self.assertEqual(Algorithms.find_substring("hello", "ll"), 2)
        self.assertEqual(Algorithms.find_substring("abc", "d"), -1)
        self.assertEqual(Algorithms.find_substring("", "a"), -1)
        self.assertEqual(Algorithms.find_substring("abc", ""), 0)
        self.assertEqual(Algorithms.find_substring("aaaa", "aa"), 0)
        self.assertEqual(Algorithms.find_substring("abcdef", "def"), 3)

    # ---------- 1.6 Простое число ----------
    def test_is_prime(self):
        self.assertTrue(Algorithms.is_prime(2))
        self.assertTrue(Algorithms.is_prime(17))
        self.assertFalse(Algorithms.is_prime(4))
        self.assertFalse(Algorithms.is_prime(1))
        self.assertFalse(Algorithms.is_prime(-7))
        self.assertFalse(Algorithms.is_prime(0))
        self.assertTrue(Algorithms.is_prime(97))

    # ---------- 1.7 Инверсия числа ----------
    def test_reverse_int(self):
        self.assertEqual(Algorithms.reverse_int(123), 321)
        self.assertEqual(Algorithms.reverse_int(-120), -21)
        self.assertEqual(Algorithms.reverse_int(0), 0)
        self.assertEqual(Algorithms.reverse_int(120), 21)
        self.assertEqual(Algorithms.reverse_int(1534236469), 0)  # переполнение
        self.assertEqual(Algorithms.reverse_int(-2147483648), 0)  # переполнение

    # ---------- 1.8 Римские цифры ----------
    def test_to_roman(self):
        self.assertEqual(Algorithms.to_roman(1), "I")
        self.assertEqual(Algorithms.to_roman(4), "IV")
        self.assertEqual(Algorithms.to_roman(9), "IX")
        self.assertEqual(Algorithms.to_roman(58), "LVIII")
        self.assertEqual(Algorithms.to_roman(1994), "MCMXCIV")
        self.assertEqual(Algorithms.to_roman(3999), "MMMCMXCIX")
        with self.assertRaises(ValueError):
            Algorithms.to_roman(0)
        with self.assertRaises(ValueError):
            Algorithms.to_roman(4000)

if __name__ == '__main__':
    unittest.main()