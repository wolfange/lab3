import random
from typing import Optional


def rand_int_array(n: int, lo: int, hi: int, *, distinct: bool = False, 
                   seed: Optional[int] = None) -> list[int]:
    """
    Генерация случайного массива целых чисел.
    
    Args:
        n: Размер массива
        lo: Нижняя граница (включительно)
        hi: Верхняя граница (включительно)
        distinct: Если True, все элементы уникальны
        seed: Seed для генератора случайных чисел (для воспроизводимости)
        
    Returns:
        Список случайных целых чисел
        
    Raises:
        ValueError: Если distinct=True и (hi - lo + 1) < n
    """
    if seed is not None:
        random.seed(seed)
    
    if distinct:
        if hi - lo + 1 < n:
            raise ValueError(
                f"Невозможно создать {n} уникальных элементов "
                f"в диапазоне [{lo}, {hi}]"
            )
        return random.sample(range(lo, hi + 1), n)
    
    return [random.randint(lo, hi) for _ in range(n)]


def nearly_sorted(n: int, swaps: int, *, seed: Optional[int] = None) -> list[int]:
    """
    Генерация почти отсортированного массива с заданным числом перестановок.
    
    Args:
        n: Размер массива
        swaps: Количество перестановок для внесения
        seed: Seed для генератора случайных чисел
        
    Returns:
        Почти отсортированный массив
    """
    if seed is not None:
        random.seed(seed)

    arr = list(range(n))
    swaps = min(swaps, n * (n - 1) // 2)
    
    for _ in range(swaps):
        i, j = random.sample(range(n), 2)
        arr[i], arr[j] = arr[j], arr[i]
    
    return arr


def many_duplicates(n: int, k_unique: int = 5, *, seed: Optional[int] = None) -> list[int]:
    """
    Генерация массива с множеством дубликатов.
    
    Args:
        n: Размер массива
        k_unique: Количество уникальных значений
        seed: Seed для генератора случайных чисел
        
    Returns:
        Массив с множеством дубликатов
    """
    if seed is not None:
        random.seed(seed)
    
    if k_unique <= 0:
        raise ValueError("k_unique должен быть положительным")
    
    unique_values = [random.randint(0, 100) for _ in range(k_unique)]
    
    return [random.choice(unique_values) for _ in range(n)]


def reverse_sorted(n: int) -> list[int]:
    """
    Генерация массива, отсортированного в обратном порядке.
    
    Args:
        n: Размер массива
        
    Returns:
        Массив, отсортированный по убыванию
    """
    return list(range(n - 1, -1, -1))


def rand_float_array(n: int, lo: float = 0.0, hi: float = 1.0, 
                     *, seed: Optional[int] = None) -> list[float]:
    """
    Генерация случайного массива чисел с плавающей точкой.
    
    Args:
        n: Размер массива
        lo: Нижняя граница (включительно)
        hi: Верхняя граница (исключительно для стандартного [0, 1))
        seed: Seed для генератора случайных чисел
        
    Returns:
        Список случайных чисел с плавающей точкой
    """
    if seed is not None:
        random.seed(seed)
    
    return [random.uniform(lo, hi) for _ in range(n)]