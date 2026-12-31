def square(x: int | float) -> int | float:
    """Return the square of x."""
    return x ** 2


def pow(x: int | float) -> int | float:
    """Return x to the power of itself."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return an object that applies function once more at each call."""
    count = 0

    def inner() -> float:
        """Apply function to x as many times as inner has been called."""
        nonlocal count
        count += 1
        result = x
        for _ in range(count):
            result = function(result)
        return result

    return inner
