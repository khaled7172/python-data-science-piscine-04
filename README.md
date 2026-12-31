*This project has been created as part of the 42 curriculum by khhammou*

## Overview

This module introduces data-oriented programming concepts and explores ways to write more reusable, structured, and maintainable Python code.

The exercises focus on statistical calculations, higher-order functions, closures, decorators, and dataclasses.

## Exercises

### Exercise 00 - Calculate My Statistics

**File:** `ex00/statistics.py`

Implement a function `ft_statistics()` that accepts a variable number of numerical arguments using `*args` and calculates statistics according to the requested `**kwargs`.

Supported statistics:

- **Mean:** Average of the values.
- **Median:** Middle value of the sorted dataset.
- **Quartile:** 25th and 75th percentiles.
- **Standard Deviation:** Measure of data dispersion.
- **Variance:** Average squared deviation from the mean.

The function must handle invalid requests and missing data without raising uncaught exceptions.

### Exercise 01 - Outer and Inner

**File:** `ex01/in_out.py`

Explore higher-order functions and closures by implementing:

- `square(x)`: Returns the square of a number.
- `pow(x)`: Raises a number to the power of itself.
- `outer(x, function)`: Returns an inner function that applies the supplied function to the current value of `x`.

Each call to the returned function uses the previous result as its new input, allowing successive calculations without global variables.

### Exercise 02 - My First Decorating

**File:** `ex02/callLimit.py`

Implement a decorator using `callLimit(limit)` to restrict how many times a decorated function can be executed.

The decorator must:

- Keep track of the number of calls.
- Allow execution while the call count is within the limit.
- Block further executions once the limit is exceeded.
- Display an error message when the function is called too many times.

This exercise introduces decorators, nested functions, and function wrappers.

### Exercise 03 - Data Class

**File:** `ex03/new_student.py`

Create a `Student` dataclass using Python's `dataclasses` module.

The class must:

- Accept a student's `name` and `surname`.
- Set `active` to `True` by default.
- Automatically generate a `login` by combining the first letter of the name with the surname.
- Generate a random 15-character lowercase student ID using `generate_id()`.
- Prevent `login` and `id` from being passed as initialization arguments.

The class must use the default dataclass string representation without implementing `__str__` or `__repr__`.

## Project Structure

```text
.
├── ex00/
│   └── statistics.py
├── ex01/
│   └── in_out.py
├── ex02/
│   └── callLimit.py
├── ex03/
│   └── new_student.py
└── README.md
```

## Technologies

- **Python 3.10**
- `dataclasses`
- `random`
- `string`

## Requirements

- Use Python 3.10.
- Use explicit imports.
- Avoid global variables.
- Do not write executable code in the global scope.
- Every program must have a `main()` function and an entry point.
- All functions, classes, and methods must have documentation strings.
- Handle exceptions properly; uncaught exceptions invalidate the exercise.
- Follow the required coding standards using `flake8`.

## Running the Exercises

Run each exercise from its directory or from the project root using Python:

```bash
python3 ex00/statistics.py
python3 ex01/in_out.py
python3 ex02/callLimit.py
python3 ex03/new_student.py
```

You can also create separate `tester.py` files to test the implementations against the expected behavior described in the subject.

## Concepts Covered

- Variable-length arguments: `*args` and `**kwargs`
- Statistical calculations
- Higher-order functions
- Closures and nested functions
- Decorators and function wrappers
- Function call management
- Python dataclasses
- Default fields and generated fields
- Random ID generation
- Code organization and documentation
