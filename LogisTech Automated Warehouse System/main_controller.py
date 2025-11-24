from singleton import Singleton
from queue_ds import Queue
from stack_ds import Stack

class MainController:
    def __init__(self):
        self.singleton = Singleton()
        self.queue = Queue()
        self.stack = Stack()

    def run_demo(self):
        print("--- Singleton Demo ---")
        self.singleton.set_value("Singleton Instance Value")
        print(f"Singleton Value: {self.singleton.get_value()}")
        
        s2 = Singleton()
        print(f"Second Singleton Reference Value: {s2.get_value()}")
        print(f"Are they the same object? {self.singleton is s2}")

        print("\n--- Queue Demo ---")
        print("Enqueueing: 1, 2, 3")
        self.queue.enqueue(1)
        self.queue.enqueue(2)
        self.queue.enqueue(3)
        print(f"Queue size: {self.queue.size()}")
        print(f"Peek: {self.queue.peek()}")
        print(f"Dequeue: {self.queue.dequeue()}")
        print(f"Queue size after dequeue: {self.queue.size()}")

        print("\n--- Stack Demo ---")
        print("Pushing: A, B, C")
        self.stack.push('A')
        self.stack.push('B')
        self.stack.push('C')
        print(f"Stack size: {self.stack.size()}")
        print(f"Peek: {self.stack.peek()}")
        print(f"Pop: {self.stack.pop()}")
        print(f"Stack size after pop: {self.stack.size()}")

        print("\n--- Algorithms Demo ---")
        from algorithms import Algorithms
        
        unsorted_list = [64, 34, 25, 12, 22, 11, 90]
        print(f"Unsorted List: {unsorted_list}")
        sorted_list = Algorithms.bubble_sort(unsorted_list.copy())
        print(f"Sorted List (Bubble Sort): {sorted_list}")

        target = 22
        index = Algorithms.binary_search(sorted_list, target)
        print(f"Binary Search for {target}: Found at index {index}")

        target_missing = 99
        index_missing = Algorithms.binary_search(sorted_list, target_missing)
        print(f"Binary Search for {target_missing}: Found at index {index_missing}")

if __name__ == "__main__":
    controller = MainController()
    controller.run_demo()
