from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLocationState(str, Enum):
    """The life-cycle status of a fleet location."""

    NEW = "NEW"
    DOWNLOADING = "DOWNLOADING"
    VALIDATING = "VALIDATING"
    BUILDING = "BUILDING"
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    ERROR = "ERROR"
    TERMINATED = "TERMINATED"
    NOT_FOUND = "NOT_FOUND"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusLocationStateOrStr: TypeAlias = Annotated[StatusLocationState | str, open_enum_validator(StatusLocationState)]
