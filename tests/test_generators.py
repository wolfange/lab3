import unittest
from lab3.generators import (
    rand_int_array,
    nearly_sorted,
    many_duplicates,
    reverse_sorted,
    rand_float_array,
)


class TestGenerators(unittest.TestCase):
    """Тесты для генераторов."""
    
    def test_rand_int_array(self):
        """Тест генерации случайного массива целых чисел."""
        arr = rand_int_array(10, 0, 100, seed=42)
        self.assertEqual(len(arr), 10)
        self.assertTrue(all(0 <= x <= 100 for x in arr))
    
    def test_rand_int_array_distinct(self):
        """Тест генерации массива с уникальными элементами."""
        arr = rand_int_array(5, 0, 10, distinct=True, seed=42)
        self.assertEqual(len(arr), 5)
        self.assertEqual(len(set(arr)), 5)
    
    def test_rand_int_array_distinct_error(self):
        """Тест ошибки при невозможности создать уникальный массив."""
        with self.assertRaises(ValueError):
            rand_int_array(10, 0, 5, distinct=True)
    
    def test_nearly_sorted(self):
        """Тест генерации почти отсортированного массива."""
        arr = nearly_sorted(10, 3, seed=42)
        self.assertEqual(len(arr), 10)
        self.assertEqual(sorted(arr), list(range(10)))
    
    def test_many_duplicates(self):
        """Тест генерации массива с дубликатами."""
        arr = many_duplicates(20, k_unique=3, seed=42)
        self.assertEqual(len(arr), 20)
        self.assertLessEqual(len(set(arr)), 3)
    
    def test_reverse_sorted(self):
        """Тест генерации обратно отсортированного массива."""
        arr = reverse_sorted(5)
        self.assertEqual(arr, [4, 3, 2, 1, 0])
    
    def test_rand_float_array(self):
        """Тест генерации массива чисел с плавающей точкой."""
        arr = rand_float_array(10, 0.0, 1.0, seed=42)
        self.assertEqual(len(arr), 10)
        self.assertTrue(all(0.0 <= x < 1.0 for x in arr))
    
    def test_rand_float_array_custom_range(self):
        """Тест генерации массива с кастомным диапазоном."""
        arr = rand_float_array(10, 5.0, 10.0, seed=42)
        self.assertEqual(len(arr), 10)
        self.assertTrue(all(5.0 <= x < 10.0 for x in arr))
    
    def test_seed_reproducibility(self):
        """Тест воспроизводимости с одинаковым seed."""
        arr1 = rand_int_array(10, 0, 100, seed=42)
        arr2 = rand_int_array(10, 0, 100, seed=42)
        self.assertEqual(arr1, arr2)


if __name__ == '__main__':
    unittest.main()