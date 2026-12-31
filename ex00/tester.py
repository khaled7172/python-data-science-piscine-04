from statistics import ft_statistics


def main():
    """Run the example of the subject, then some other cases."""
    ft_statistics(1, 42, 360, 11, 64, toto="mean", tutu="median",
                  tata="quartile")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, hello="std",
                  world="var")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, ejfhhe="heheh",
                  ejdjdejn="kdekem")
    print("-----")
    ft_statistics(toto="mean", tutu="median", tata="quartile")

    print("--- other cases ---")
    ft_statistics(1, "2", toto="mean")
    ft_statistics(1, 2, 3, 4, a="median", b="quartile", c=42)
    ft_statistics(7, a="median", b="quartile", c="std")


if __name__ == "__main__":
    main()
