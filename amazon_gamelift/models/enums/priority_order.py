from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PriorityOrder(str, Enum):
    LATENCY = "LATENCY"
    COST = "COST"
    DESTINATION = "DESTINATION"
    LOCATION = "LOCATION"

    __str__ = str.__str__


PriorityOrderOrStr: TypeAlias = Annotated[PriorityOrder | str, open_enum_validator(PriorityOrder)]
