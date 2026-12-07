from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UtilizationStatus(str, Enum):
    """Indicates whether the game server is currently available for new games or is busy. Possible statuses include:
    AVAILABLE - The game server is available to be claimed. A game server that has been claimed remains in this status
    until it reports game hosting activity. UTILIZED - The game server is currently hosting a game session with
    players."""

    AVAILABLE = "AVAILABLE"
    UTILIZED = "UTILIZED"

    __str__ = str.__str__


UtilizationStatusOrStr: TypeAlias = Annotated[UtilizationStatus | str, open_enum_validator(UtilizationStatus)]
