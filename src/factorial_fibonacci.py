def factorial(n: int) -> int:
    """
    Вычисление факториала числа n итеративным методом.
    
    Args:
        n: Неотрицательное целое число
        
    Returns:
        Факториал числа n
        
    Raises:
        ValueError: Если n < 0
    """
    if n < 0:
        raise ValueError("Факториал определен только для неотрицательных чисел")
    if n == 0:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n: int) -> int:
    """
    Вычисление факториала числа n рекурсивным методом.
    
    Args:
        n: Неотрицательное целое число
        
    Returns:
        Факториал числа n
        
    Raises:
        ValueError: Если n < 0
    """
    if n < 0:
        raise ValueError("Факториал определен только для неотрицательных чисел")
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


def fibo(n: int) -> int:
    """
    Вычисление n-го числа Фибоначчи итеративным методом.
    
    Args:
        n: Неотрицательное целое число (индекс числа Фибоначчи)
        
    Returns:
        n-е число Фибоначчи (F(0)=0, F(1)=1, F(2)=1, ...)
        
    Raises:
        ValueError: Если n < 0
    """
    if n < 0:
        raise ValueError("Числа Фибоначчи определены только для неотрицательных чисел")
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibo_recursive(n: int) -> int:
    """
    Вычисление n-го числа Фибоначчи рекурсивным методом.
    
    Args:
        n: Неотрицательное целое число (индекс числа Фибоначчи)
        
    Returns:
        n-е число Фибоначчи (F(0)=0, F(1)=1, F(2)=1, ...)
        
    Raises:
        ValueError: Если n < 0
    """
    if n < 0:
        raise ValueError("Числа Фибоначчи определены только для неотрицательных чисел")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibo_recursive(n - 1) + fibo_recursive(n - 2)