import unittest
import threading
from singleton import Singleton
from queue_ds import Queue
from stack_ds import Stack

class TestSingleton(unittest.TestCase):
    def test_singleton_instance(self):
        s1 = Singleton()
        s2 = Singleton()
        self.assertIs(s1, s2)

    def test_singleton_value(self):
        s1 = Singleton()
        s1.set_value(42)
        s2 = Singleton()
        self.assertEqual(s2.get_value(), 42)

    def test_singleton_thread_safety(self):
        # Basic thread safety test
        s1 = Singleton()
        def set_val():
            s = Singleton()
            s.set_value(100)
        
        t = threading.Thread(target=set_val)
        t.start()
        t.join()
        self.assertEqual(s1.get_value(), 100)

class TestQueue(unittest.TestCase):
    def setUp(self):
        self.queue = Queue()

    def test_enqueue_dequeue(self):
        self.queue.enqueue(1)
        self.queue.enqueue(2)
        self.assertEqual(self.queue.dequeue(), 1)
        self.assertEqual(self.queue.dequeue(), 2)

    def test_peek(self):
        self.queue.enqueue('a')
        self.assertEqual(self.queue.peek(), 'a')
        self.assertEqual(self.queue.size(), 1)

    def test_is_empty(self):
        self.assertTrue(self.queue.is_empty())
        self.queue.enqueue(1)
        self.assertFalse(self.queue.is_empty())

    def test_empty_exception(self):
        with self.assertRaises(IndexError):
            self.queue.dequeue()

class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack = Stack()

    def test_push_pop(self):
        self.stack.push(10)
        self.stack.push(20)
        self.assertEqual(self.stack.pop(), 20)
        self.assertEqual(self.stack.pop(), 10)

    def test_peek(self):
        self.stack.push('x')
        self.assertEqual(self.stack.peek(), 'x')
        self.assertEqual(self.stack.size(), 1)

    def test_is_empty(self):
        self.assertTrue(self.stack.is_empty())
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())

    def test_empty_exception(self):
        with self.assertRaises(IndexError):
            self.stack.pop()

if __name__ == '__main__':
    unittest.main()
