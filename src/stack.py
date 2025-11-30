from typing import Optional


class Node:
    """Узел связного списка."""
    def __init__(self, value: int, next_node: Optional['Node'] = None):
        self.value = value
        self.next = next_node


class Stack:
    """
    Реализация стека на основе связного списка.
    
    Поддерживает операции:
    - push(x): Добавить элемент
    - pop(): Извлечь элемент (выбрасывает IndexError при пустом стеке)
    - peek(): Посмотреть верхний элемент (выбрасывает IndexError при пустом стеке)
    - is_empty(): Проверить, пуст ли стек
    - __len__(): Получить размер стека
    - min(): Получить минимальный элемент за O(1) (Medium уровень)
    """
    
    def __init__(self):
        """Инициализация пустого стека."""
        self._head: Optional[Node] = None
        self._size = 0
        self._min_stack: list[int] = []
    
    def push(self, x: int) -> None:
        """
        Добавить элемент в стек.
        
        Args:
            x: Элемент для добавления
        """
        new_node = Node(x, self._head)
        self._head = new_node
        self._size += 1
        
        if not self._min_stack or x <= self._min_stack[-1]:
            self._min_stack.append(x)
    
    def pop(self) -> int:
        """
        Извлечь элемент из стека.
        
        Returns:
            Верхний элемент стека
            
        Raises:
            IndexError: Если стек пуст
        """
        if self.is_empty():
            raise IndexError("Попытка извлечения из пустого стека")
        
        value = self._head.value
        self._head = self._head.next
        self._size -= 1
        
        if self._min_stack and value == self._min_stack[-1]:
            self._min_stack.pop()
        
        return value
    
    def peek(self) -> int:
        """
        Посмотреть верхний элемент без извлечения.
        
        Returns:
            Верхний элемент стека
            
        Raises:
            IndexError: Если стек пуст
        """
        if self.is_empty():
            raise IndexError("Попытка просмотра пустого стека")
        return self._head.value
    
    def is_empty(self) -> bool:
        """
        Проверить, пуст ли стек.
        
        Returns:
            True если стек пуст, False иначе
        """
        return self._head is None
    
    def __len__(self) -> int:
        """
        Получить размер стека.
        
        Returns:
            Количество элементов в стеке
        """
        return self._size
    
    def min(self) -> int:
        """
        Получить минимальный элемент за O(1).
        
        Returns:
            Минимальный элемент в стеке
            
        Raises:
            IndexError: Если стек пуст
        """
        if self.is_empty():
            raise IndexError("Попытка получения минимума из пустого стека")
        return self._min_stack[-1]


class StackList:
    """
    Реализация стека на основе списка (list).
    
    Альтернативная реализация для сравнения производительности.
    """
    
    def __init__(self):
        """Инициализация пустого стека."""
        self._items: list[int] = []
        self._min_stack: list[int] = []
    
    def push(self, x: int) -> None:
        """Добавить элемент в стек."""
        self._items.append(x)
        if not self._min_stack or x <= self._min_stack[-1]:
            self._min_stack.append(x)
    
    def pop(self) -> int:
        """Извлечь элемент из стека."""
        if self.is_empty():
            raise IndexError("Попытка извлечения из пустого стека")
        
        value = self._items.pop()
        if self._min_stack and value == self._min_stack[-1]:
            self._min_stack.pop()
        
        return value
    
    def peek(self) -> int:
        """Посмотреть верхний элемент."""
        if self.is_empty():
            raise IndexError("Попытка просмотра пустого стека")
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """Проверить, пуст ли стек."""
        return len(self._items) == 0
    
    def __len__(self) -> int:
        """Получить размер стека."""
        return len(self._items)
    
    def min(self) -> int:
        """Получить минимальный элемент за O(1)."""
        if self.is_empty():
            raise IndexError("Попытка получения минимума из пустого стека")
        return self._min_stack[-1]