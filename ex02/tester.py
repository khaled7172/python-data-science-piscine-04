from callLimit import callLimit


@callLimit(3)
def f():
    """Print the name of the function, 3 times at most."""
    print("f()")


@callLimit(1)
def g():
    """Print the name of the function, once at most."""
    print("g()")


def main():
    """Run the example of the subject."""
    for i in range(3):
        f()
        g()


if __name__ == "__main__":
    main()
