import threading

class Singleton:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            with cls._lock:
                # Double-checked locking
                if not cls._instance:
                    cls._instance = super(Singleton, cls).__new__(cls)
        return cls._instance

    def __init__(self, value=None):
        # Prevent re-initialization if already initialized
        if not hasattr(self, 'initialized'):
            self.value = value
            self.initialized = True

    def get_value(self):
        return self.value

    def set_value(self, value):
        self.value = value
