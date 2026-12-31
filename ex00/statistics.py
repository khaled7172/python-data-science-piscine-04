from typing import Any


def mean(values: list[int | float]) -> float:
    """Return the mean of sorted values."""
    return sum(values) / len(values)


def median(values: list[int | float]) -> int | float:
    """Return the median of sorted values."""
    middle = len(values) // 2
    if len(values) % 2:
        return values[middle]
    return (values[middle - 1] + values[middle]) / 2


def percentile(values: list[int | float], ratio: float) -> float:
    """Return the value at a ratio (0 to 1) of sorted values."""
    position = (len(values) - 1) * ratio
    low = int(position)
    high = min(low + 1, len(values) - 1)
    return float(values[low]
                 + (values[high] - values[low]) * (position - low))


def quartile(values: list[int | float]) -> list[float]:
    """Return the first (25%) and third (75%) quartiles of sorted values."""
    return [percentile(values, 0.25), percentile(values, 0.75)]


def var(values: list[int | float]) -> float:
    """Return the population variance of the values."""
    average = mean(values)
    return sum((value - average) ** 2 for value in values) / len(values)


def std(values: list[int | float]) -> float:
    """Return the population standard deviation of the values."""
    return var(values) ** 0.5


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Print the statistics of args that are asked in the kwargs values.

    Knows mean, median, quartile, std and var; other requests are ignored.
    Prints ERROR for each known request that can't be calculated.
    """
    functions = {"mean": mean, "median": median, "quartile": quartile,
                 "std": std, "var": var}
    valid = bool(args) and all(type(arg) in (int, float) for arg in args)
    for request in kwargs.values():
        if not isinstance(request, str) or request not in functions:
            continue
        try:
            if not valid:
                raise ValueError("args must be int or float")
            print(f"{request} : {functions[request](sorted(args))}")
        except (ValueError, OverflowError):
            print("ERROR")
