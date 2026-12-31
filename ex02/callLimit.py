from typing import Any


def callLimit(limit: int):
    """Return a decorator that blocks a function after limit calls."""
    count = 0

    def callLimiter(function):
        """Return the function with its number of calls limited."""

        def limit_function(*args: Any, **kwds: Any):
            """Call the function, or print an error above the limit."""
            nonlocal count
            if count >= limit:
                print(f"Error: {function} call too many times")
                return None
            count += 1
            return function(*args, **kwds)

        return limit_function

    return callLimiter
