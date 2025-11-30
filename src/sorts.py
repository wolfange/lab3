from typing import TypeVar, Callable, Any, Optional

T = TypeVar('T')


def _compare(a: T, b: T, key: Optional[Callable[[T], Any]] = None, 
             cmp: Optional[Callable[[T, T], int]] = None) -> int:
    """
    Вспомогательная функция для сравнения элементов.
    
    Args:
        a: Первый элемент
        b: Второй элемент
        key: Функция извлечения ключа
        cmp: Функция сравнения (возвращает -1, 0, 1)
        
    Returns:
        -1 если a < b, 0 если a == b, 1 если a > b
    """
    if cmp is not None:
        return cmp(a, b)
    
    if key is not None:
        key_a = key(a)
        key_b = key(b)
        if key_a < key_b:
            return -1
        elif key_a > key_b:
            return 1
        else:
            return 0
    
    if a < b:
        return -1
    elif a > b:
        return 1
    else:
        return 0


def bubble_sort(a: list[int], key: Optional[Callable[[int], Any]] = None,
                cmp: Optional[Callable[[int, int], int]] = None) -> list[int]:
    """
    Пузырьковая сортировка.
    
    Args:
        a: Список целых чисел для сортировки
        key: Функция извлечения ключа (опционально)
        cmp: Функция сравнения (опционально)
        
    Returns:
        Отсортированный список (новая копия)
    """
    arr = a.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if _compare(arr[j], arr[j + 1], key, cmp) > 0:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def quick_sort(a: list[int], key: Optional[Callable[[int], Any]] = None,
               cmp: Optional[Callable[[int, int], int]] = None) -> list[int]:
    """
    Быстрая сортировка (Quick Sort).
    
    Args:
        a: Список целых чисел для сортировки
        key: Функция извлечения ключа (опционально)
        cmp: Функция сравнения (опционально)
        
    Returns:
        Отсортированный список (новая копия)
    """
    if len(a) <= 1:
        return a.copy()
    
    pivot = a[len(a) // 2]
    left = []
    middle = []
    right = []
    
    for x in a:
        comp = _compare(x, pivot, key, cmp)
        if comp < 0:
            left.append(x)
        elif comp == 0:
            middle.append(x)
        else:
            right.append(x)
    
    return quick_sort(left, key, cmp) + middle + quick_sort(right, key, cmp)


def counting_sort(a: list[int], key: Optional[Callable[[int], Any]] = None,
                  cmp: Optional[Callable[[int, int], int]] = None) -> list[int]:
    """
    Сортировка подсчетом (Counting Sort).
    
    Примечание: key и cmp игнорируются для counting sort,
    так как алгоритм работает только с целыми числами.
    
    Args:
        a: Список целых чисел для сортировки
        key: Игнорируется
        cmp: Игнорируется
        
    Returns:
        Отсортированный список (новая копия)
    """
    if not a:
        return []
    
    min_val = a[0]
    max_val = a[0]
    for num in a:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
    
    count = [0] * (max_val - min_val + 1)
    for num in a:
        count[num - min_val] += 1
    
    sorted_arr = []
    for i, c in enumerate(count):
        sorted_arr.extend([i + min_val] * c)
    
    return sorted_arr


def _counting_sort_by_digit(arr: list[int], exp: int, base: int) -> list[int]:
    """Вспомогательная функция для поразрядной сортировки."""
    n = len(arr)
    output = [0] * n
    count = [0] * base
    
    for i in range(n):
        index = (arr[i] // exp) % base
        count[index] += 1
    
    for i in range(1, base):
        count[i] += count[i - 1]
    
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % base
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1
    
    return output


def radix_sort(a: list[int], base: int = 10, 
               key: Optional[Callable[[int], Any]] = None,
               cmp: Optional[Callable[[int], int]] = None) -> list[int]:
    """
    Поразрядная сортировка (Radix Sort).
    
    Примечание: key и cmp игнорируются, так как алгоритм работает
    только с неотрицательными целыми числами.
    
    Args:
        a: Список неотрицательных целых чисел
        base: Основание системы счисления (по умолчанию 10)
        key: Игнорируется
        cmp: Игнорируется
        
    Returns:
        Отсортированный список (новая копия)
    """
    if not a:
        return []
    
    negative = [x for x in a if x < 0]
    positive = [x for x in a if x >= 0]
    
    result = []
    
    if negative:
        negative_abs = [-x for x in negative]
        sorted_negative_abs = _radix_sort_positive(negative_abs, base)
        result = [-x for x in reversed(sorted_negative_abs)]
    
    if positive:
        sorted_positive = _radix_sort_positive(positive, base)
        result.extend(sorted_positive)
    
    return result


def _radix_sort_positive(a: list[int], base: int) -> list[int]:
    """Вспомогательная функция для сортировки неотрицательных чисел."""
    if not a:
        return []
    
    max_val = a[0]
    for num in a:
        if num > max_val:
            max_val = num
    
    arr = a.copy()
    exp = 1
    while max_val // exp > 0:
        arr = _counting_sort_by_digit(arr, exp, base)
        exp *= base
    
    return arr


def bucket_sort(a: list[float], buckets: Optional[int] = None,
                key: Optional[Callable[[float], Any]] = None,
                cmp: Optional[Callable[[float, float], int]] = None) -> list[float]:
    """
    Блочная сортировка (Bucket Sort).
    
    По умолчанию работает с числами в диапазоне [0, 1).
    Для других диапазонов выполняется нормализация.
    
    Args:
        a: Список чисел с плавающей точкой
        buckets: Количество корзин (по умолчанию len(a))
        key: Функция извлечения ключа (опционально)
        cmp: Функция сравнения (опционально)
        
    Returns:
        Отсортированный список (новая копия)
    """
    if not a:
        return []
    
    if buckets is None:
        buckets = len(a)
    
    min_val = a[0]
    max_val = a[0]
    for num in a:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
    
    if min_val == max_val:
        return a.copy()
    
    bucket_list = [[] for _ in range(buckets)]
    
    for num in a:
        normalized = (num - min_val) / (max_val - min_val)
        if normalized >= 1.0:
            normalized = 0.999999999
        index = int(normalized * buckets)
        bucket_list[index].append(num)
    
    sorted_arr = []
    for bucket in bucket_list:
        if bucket:
            sorted_bucket = _sort_bucket(bucket, key, cmp)
            sorted_arr.extend(sorted_bucket)
    
    return sorted_arr


def _sort_bucket(bucket: list[float], key: Optional[Callable[[float], Any]] = None,
                 cmp: Optional[Callable[[float, float], int]] = None) -> list[float]:
    """Сортировка элементов в корзине."""
    arr = bucket.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if _compare(arr[j], arr[j + 1], key, cmp) > 0:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def _heapify(arr: list[int], n: int, i: int, key: Optional[Callable[[int], Any]] = None,
             cmp: Optional[Callable[[int, int], int]] = None) -> None:
    """Вспомогательная функция для heap sort."""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and _compare(arr[left], arr[largest], key, cmp) > 0:
        largest = left
    
    if right < n and _compare(arr[right], arr[largest], key, cmp) > 0:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _heapify(arr, n, largest, key, cmp)


def heap_sort(a: list[int], key: Optional[Callable[[int], Any]] = None,
              cmp: Optional[Callable[[int, int], int]] = None) -> list[int]:
    """
    Пирамидальная сортировка (Heap Sort).
    
    Args:
        a: Список целых чисел для сортировки
        key: Функция извлечения ключа (опционально)
        cmp: Функция сравнения (опционально)
        
    Returns:
        Отсортированный список (новая копия)
    """
    arr = a.copy()
    n = len(arr)
    
    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i, key, cmp)
    
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _heapify(arr, i, 0, key, cmp)
    
    return arr