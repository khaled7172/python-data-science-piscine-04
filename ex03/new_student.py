import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Return a random id of 15 lowercase letters."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """Representing a student, with a generated login and id."""

    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False, default_factory=generate_id)

    def __post_init__(self) -> None:
        """Create the login: first letter of the name, then the surname."""
        self.login = self.name[:1] + self.surname
