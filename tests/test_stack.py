import unittest
from lab3.stack import Stack, StackList


class TestStack(unittest.TestCase):
    """Тесты для стека на связном списке."""
    
    def test_empty_stack(self):
        """Тест пустого стека."""
        stack = Stack()
        self.assertTrue(stack.is_empty())
        self.assertEqual(len(stack), 0)
        with self.assertRaises(IndexError):
            stack.pop()
        with self.assertRaises(IndexError):
            stack.peek()
    
    def test_push_pop(self):
        """Тест добавления и извлечения элементов."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        
        self.assertFalse(stack.is_empty())
        self.assertEqual(len(stack), 3)
        
        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        
        self.assertTrue(stack.is_empty())
    
    def test_peek(self):
        """Тест просмотра верхнего элемента."""
        stack = Stack()
        stack.push(10)
        stack.push(20)
        
        self.assertEqual(stack.peek(), 20)
        self.assertEqual(len(stack), 2)
        
        stack.pop()
        self.assertEqual(stack.peek(), 10)
    
    def test_min(self):
        """Тест получения минимального элемента."""
        stack = Stack()
        stack.push(5)
        stack.push(2)
        stack.push(8)
        stack.push(1)
        
        self.assertEqual(stack.min(), 1)
        stack.pop()
        self.assertEqual(stack.min(), 2)
        stack.pop()
        self.assertEqual(stack.min(), 2)
    
    def test_min_empty(self):
        """Тест min() на пустом стеке."""
        stack = Stack()
        with self.assertRaises(IndexError):
            stack.min()


class TestStackList(unittest.TestCase):
    """Тесты для стека на списке."""
    
    def test_basic_operations(self):
        """Тест базовых операций."""
        stack = StackList()
        stack.push(1)
        stack.push(2)
        
        self.assertEqual(stack.peek(), 2)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        self.assertTrue(stack.is_empty())
    
    def test_min(self):
        """Тест min() для StackList."""
        stack = StackList()
        stack.push(3)
        stack.push(1)
        stack.push(4)
        
        self.assertEqual(stack.min(), 1)


if __name__ == '__main__':
    unittest.main()