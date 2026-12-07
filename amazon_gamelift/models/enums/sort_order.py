from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrder(str, Enum):
    """Indicates how to sort the returned data based on game server registration timestamp. Use ASCENDING to retrieve
    oldest game servers first, or use DESCENDING to retrieve newest game servers first. If this parameter is left empty,
    game servers are returned in no particular order."""

    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"

    __str__ = str.__str__


SortOrderOrStr: TypeAlias = Annotated[SortOrder | str, open_enum_validator(SortOrder)]
