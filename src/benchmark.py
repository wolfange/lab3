import time
from typing import Callable, Any, Dict


def timeit_once(func: Callable, *args: Any, **kwargs: Any) -> float:
    """
    Измерение времени выполнения функции один раз.
    
    Args:
        func: Функция для измерения
        *args: Позиционные аргументы для функции
        **kwargs: Именованные аргументы для функции
        
    Returns:
        Время выполнения в секундах (float)
    """
    start_time = time.perf_counter()
    func(*args, **kwargs)
    end_time = time.perf_counter()
    return end_time - start_time


def benchmark_sorts(arrays: Dict[str, list], 
                   algos: Dict[str, Callable]) -> Dict[str, Dict[str, float]]:
    """
    Бенчмаркинг различных алгоритмов сортировки на различных наборах данных.
    Каждый алгоритм получает копию массива, чтобы не изменять оригинальные данные.
    
    Args:
        arrays: Словарь {имя_массива: массив} с тестовыми данными
        algos: Словарь {имя_алгоритма: функция_сортировки} с алгоритмами
        
    Returns:
        Словарь результатов в формате:
        {
            "имя_массива": {
                "имя_алгоритма": время_выполнения
            }
        }
    """
    results: Dict[str, Dict[str, float]] = {}
    
    for array_name, array in arrays.items():
        results[array_name] = {}

        for algo_name, algo in algos.items():
            array_copy = array.copy()
            duration = timeit_once(algo, array_copy)

            results[array_name][algo_name] = duration
    
    return results


def benchmark_factorial_fibonacci(
    n_values: list[int],
    functions: Dict[str, Callable[[int], int]]
) -> Dict[str, Dict[int, float]]:
    """
    Бенчмаркинг функций факториала и Фибоначчи на различных значениях n.
    
    Args:
        n_values: Список значений n для тестирования
        functions: Словарь {имя_функции: функция} с функциями для тестирования
        
    Returns:
        Словарь результатов в формате:
        {
            "имя_функции": {
                n: время_выполнения
            }
        }
    """
    results: Dict[str, Dict[int, float]] = {}
    
    for func_name, func in functions.items():
        results[func_name] = {}
        
        for n in n_values:
            try:
                duration = timeit_once(func, n)
                results[func_name][n] = duration
            except (ValueError, RecursionError) as e:
                results[func_name][n] = -1.0  # -1 означает ошибку
    
    return results