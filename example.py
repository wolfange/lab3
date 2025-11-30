from lab3 import (
    factorial,
    factorial_recursive,
    fibo,
    fibo_recursive,
    bubble_sort,
    quick_sort,
    counting_sort,
    radix_sort,
    bucket_sort,
    heap_sort,
    Stack,
    rand_int_array,
    nearly_sorted,
    benchmark_sorts,
    benchmark_factorial_fibonacci,
)

def main():
    """Демонстрация основных возможностей."""
    
    print("Лабораторная работа №3: Алгоритмический мини-пакет")
    
    print("\n1. Факториал и Фибоначчи:")
    print(f"   factorial(5) = {factorial(5)}")
    print(f"   factorial_recursive(5) = {factorial_recursive(5)}")
    print(f"   fibo(10) = {fibo(10)}")
    print(f"   fibo_recursive(10) = {fibo_recursive(10)}")
    
    print("\n2. Алгоритмы сортировки:")
    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"   Исходный массив: {arr}")
    print(f"   Bubble sort: {bubble_sort(arr)}")
    print(f"   Quick sort: {quick_sort(arr)}")
    print(f"   Counting sort: {counting_sort(arr)}")
    print(f"   Radix sort: {radix_sort(arr)}")
    print(f"   Heap sort: {heap_sort(arr)}")
    
    float_arr = [0.897, 0.565, 0.656, 0.1234, 0.665, 0.3434]
    print(f"\n   Float массив: {float_arr}")
    print(f"   Bucket sort: {bucket_sort(float_arr)}")
    
    print("\n3. Структуры данных:")
    
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(f"   Stack: push(1,2,3)")
    print(f"   Stack peek: {stack.peek()}")
    print(f"   Stack min: {stack.min()}")
    print(f"   Stack pop: {stack.pop()}")
    
    
    print("\n4. Генераторы тест-кейсов:")
    test_arr = rand_int_array(10, 0, 100, seed=42)
    print(f"   rand_int_array(10, 0, 100): {test_arr}")
    
    nearly = nearly_sorted(10, 3, seed=42)
    print(f"   nearly_sorted(10, 3): {nearly}")
    
    print("\n5. Бенчмаркинг сортировок:")
    arrays = {
        "small": rand_int_array(100, 0, 100, seed=42),
        "medium": rand_int_array(1000, 0, 1000, seed=42),
    }
    
    algos = {
        "bubble": bubble_sort,
        "quick": quick_sort,
        "heap": heap_sort,
    }
    
    results = benchmark_sorts(arrays, algos)
    for array_name, times in results.items():
        print(f"   {array_name}:")
        for algo_name, time in times.items():
            print(f"     {algo_name}: {time:.6f}s")
    
    print("\n6. Бенчмаркинг факториала и Фибоначчи:")
    n_values = [5, 10, 15, 20]
    funcs = {
        "factorial": factorial,
        "factorial_recursive": factorial_recursive,
        "fibo": fibo,
        "fibo_recursive": fibo_recursive,
    }
    
    fibo_results = benchmark_factorial_fibonacci(n_values, funcs)
    for func_name, times in fibo_results.items():
        print(f"   {func_name}:")
        for n, time in times.items():
            if time >= 0:
                print(f"     n={n}: {time:.6f}s")
            else:
                print(f"     n={n}: ошибка (слишком большое значение или рекурсия)")
    

if __name__ == "__main__":
    main()