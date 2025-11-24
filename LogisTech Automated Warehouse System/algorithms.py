class Algorithms:
    @staticmethod
    def bubble_sort(arr):
        """Sorts an array using Bubble Sort algorithm."""
        n = len(arr)
        # Optimize: if no swap happens in inner loop, array is sorted
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr

    @staticmethod
    def binary_search(arr, target):
        """
        Searches for a target value in a sorted array using Binary Search.
        Returns the index if found, else -1.
        """
        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = (low + high) // 2
            if arr[mid] < target:
                low = mid + 1
            elif arr[mid] > target:
                high = mid - 1
            else:
                return mid
        return -1
