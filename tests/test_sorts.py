import unittest
from lab3.sorts import (
    bubble_sort,
    quick_sort,
    counting_sort,
    radix_sort,
    bucket_sort,
    heap_sort,
)


class TestSorts(unittest.TestCase):
    """Тесты для всех алгоритмов сортировки."""
    
    def test_empty_array(self):
        """Тест сортировки пустого массива."""
        arr = []
        self.assertEqual(bubble_sort(arr), [])
        self.assertEqual(quick_sort(arr), [])
        self.assertEqual(counting_sort(arr), [])
        self.assertEqual(radix_sort(arr), [])
        self.assertEqual(bucket_sort([]), [])
        self.assertEqual(heap_sort(arr), [])
    
    def test_single_element(self):
        """Тест сортировки массива с одним элементом."""
        arr = [5]
        self.assertEqual(bubble_sort(arr), [5])
        self.assertEqual(quick_sort(arr), [5])
        self.assertEqual(counting_sort(arr), [5])
        self.assertEqual(radix_sort(arr), [5])
        self.assertEqual(bucket_sort([0.5]), [0.5])
        self.assertEqual(heap_sort(arr), [5])
    
    def test_sorted_array(self):
        """Тест сортировки уже отсортированного массива."""
        arr = [1, 2, 3, 4, 5]
        expected = [1, 2, 3, 4, 5]
        self.assertEqual(bubble_sort(arr), expected)
        self.assertEqual(quick_sort(arr), expected)
        self.assertEqual(counting_sort(arr), expected)
        self.assertEqual(radix_sort(arr), expected)
        self.assertEqual(heap_sort(arr), expected)
    
    def test_reverse_sorted(self):
        """Тест сортировки обратно отсортированного массива."""
        arr = [5, 4, 3, 2, 1]
        expected = [1, 2, 3, 4, 5]
        self.assertEqual(bubble_sort(arr), expected)
        self.assertEqual(quick_sort(arr), expected)
        self.assertEqual(counting_sort(arr), expected)
        self.assertEqual(radix_sort(arr), expected)
        self.assertEqual(heap_sort(arr), expected)
    
    def test_random_array(self):
        """Тест сортировки случайного массива."""
        arr = [64, 34, 25, 12, 22, 11, 90]
        expected = [11, 12, 22, 25, 34, 64, 90]
        self.assertEqual(bubble_sort(arr), expected)
        self.assertEqual(quick_sort(arr), expected)
        self.assertEqual(counting_sort(arr), expected)
        self.assertEqual(radix_sort(arr), expected)
        self.assertEqual(heap_sort(arr), expected)
    
    def test_duplicates(self):
        """Тест сортировки массива с дубликатами."""
        arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
        expected = [1, 1, 2, 3, 3, 4, 5, 5, 6, 9]
        self.assertEqual(bubble_sort(arr), expected)
        self.assertEqual(quick_sort(arr), expected)
        self.assertEqual(counting_sort(arr), expected)
        self.assertEqual(radix_sort(arr), expected)
        self.assertEqual(heap_sort(arr), expected)
    
    def test_negative_numbers(self):
        """Тест сортировки массива с отрицательными числами."""
        arr = [-5, 3, -2, 0, 1, -1]
        expected = [-5, -2, -1, 0, 1, 3]
        self.assertEqual(bubble_sort(arr), expected)
        self.assertEqual(quick_sort(arr), expected)
        self.assertEqual(counting_sort(arr), expected)
        self.assertEqual(radix_sort(arr), expected)
        self.assertEqual(heap_sort(arr), expected)
    
    def test_bucket_sort_float(self):
        """Тест bucket sort для чисел с плавающей точкой."""
        arr = [0.897, 0.565, 0.656, 0.1234, 0.665, 0.3434]
        expected = sorted(arr)
        result = bucket_sort(arr)
        self.assertEqual(len(result), len(expected))
        for i, (r, e) in enumerate(zip(result, expected)):
            self.assertAlmostEqual(r, e, places=5, msg=f"Index {i}")
    
    def test_radix_sort_base(self):
        """Тест radix sort с разными основаниями."""
        arr = [170, 45, 75, 90, 2, 802, 24, 66]
        expected = [2, 24, 45, 66, 75, 90, 170, 802]
        self.assertEqual(radix_sort(arr, base=10), expected)
        self.assertEqual(radix_sort(arr, base=2), expected)
    
    def test_immutability(self):
        """Тест, что исходный массив не изменяется."""
        arr = [3, 1, 4, 1, 5]
        original = arr.copy()
        bubble_sort(arr)
        quick_sort(arr)
        counting_sort(arr)
        radix_sort(arr)
        heap_sort(arr)
        self.assertEqual(arr, original)
    
    def test_key_function(self):
        """Тест сортировки с функцией key."""
        arr = [-5, 3, -2, 0, 1, -1]
        result = quick_sort(arr, key=lambda x: abs(x))
        expected = [0, 1, -1, -2, 3, -5]
        self.assertEqual(result, expected)
    
    def test_cmp_function(self):
        """Тест сортировки с функцией сравнения."""
        arr = [5, 2, 8, 1, 9]
        result = quick_sort(arr, cmp=lambda a, b: -1 if a > b else (1 if a < b else 0))
        expected = [9, 8, 5, 2, 1]
        self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main()