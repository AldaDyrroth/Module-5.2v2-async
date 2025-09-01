from functools import wraps

class Deco:

    @staticmethod
    def count_of_calls(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            wrapper.count += 1
            return func(*args, **kwargs)
        wrapper.count = 0
        return wrapper
