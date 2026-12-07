from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AcceptanceType(str, Enum):
    """Player response to the proposed match."""

    ACCEPT = "ACCEPT"
    REJECT = "REJECT"

    __str__ = str.__str__


AcceptanceTypeOrStr: TypeAlias = Annotated[AcceptanceType | str, open_enum_validator(AcceptanceType)]
