import unittest
from lab3.factorial_fibonacci import (
    factorial,
    factorial_recursive,
    fibo,
    fibo_recursive,
)


class TestFactorial(unittest.TestCase):
    """Тесты для функции факториала."""
    
    def test_factorial_zero(self):
        """Тест факториала нуля."""
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial_recursive(0), 1)
    
    def test_factorial_one(self):
        """Тест факториала единицы."""
        self.assertEqual(factorial(1), 1)
        self.assertEqual(factorial_recursive(1), 1)
    
    def test_factorial_small(self):
        """Тест факториала малых чисел."""
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial_recursive(5), 120)
        self.assertEqual(factorial(10), 3628800)
        self.assertEqual(factorial_recursive(10), 3628800)
    
    def test_factorial_negative(self):
        """Тест факториала отрицательных чисел."""
        with self.assertRaises(ValueError):
            factorial(-1)
        with self.assertRaises(ValueError):
            factorial_recursive(-1)
    
    def test_factorial_consistency(self):
        """Тест согласованности итеративной и рекурсивной версий."""
        for n in range(10):
            self.assertEqual(factorial(n), factorial_recursive(n))


class TestFibonacci(unittest.TestCase):
    """Тесты для функции Фибоначчи."""
    
    def test_fibo_zero(self):
        """Тест нулевого числа Фибоначчи."""
        self.assertEqual(fibo(0), 0)
        self.assertEqual(fibo_recursive(0), 0)
    
    def test_fibo_one(self):
        """Тест первого числа Фибоначчи."""
        self.assertEqual(fibo(1), 1)
        self.assertEqual(fibo_recursive(1), 1)
    
    def test_fibo_sequence(self):
        """Тест последовательности Фибоначчи."""
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        for i, val in enumerate(expected):
            self.assertEqual(fibo(i), val, f"F({i})")
            self.assertEqual(fibo_recursive(i), val, f"F({i}) recursive")
    
    def test_fibo_negative(self):
        """Тест отрицательных индексов."""
        with self.assertRaises(ValueError):
            fibo(-1)
        with self.assertRaises(ValueError):
            fibo_recursive(-1)
    
    def test_fibo_consistency(self):
        """Тест согласованности итеративной и рекурсивной версий."""
        for n in range(15):
            self.assertEqual(fibo(n), fibo_recursive(n), f"F({n})")


if __name__ == '__main__':
    unittest.main()