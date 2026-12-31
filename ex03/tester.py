from new_student import Student


def main():
    """Run the examples of the subject."""
    student = Student(name="Edward", surname="agle")
    print(student)

    print("--- error cases ---")
    try:
        print(Student(name="Edward", surname="agle", id="toto"))
    except TypeError as error:
        print(f"TypeError: {error}")
    try:
        print(Student(name="Edward", surname="agle", login="toto"))
    except TypeError as error:
        print(f"TypeError: {error}")


if __name__ == "__main__":
    main()
