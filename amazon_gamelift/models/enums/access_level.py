from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessLevel(str, Enum):
    """The type of access for the container."""

    READ_ONLY = "READ_ONLY"
    READ_AND_WRITE = "READ_AND_WRITE"

    __str__ = str.__str__


AccessLevelOrStr: TypeAlias = Annotated[AccessLevel | str, open_enum_validator(AccessLevel)]
