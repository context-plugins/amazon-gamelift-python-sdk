from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UtilizationStatusUpdateGameServerInput(str, Enum):
    """Indicates if the game server is available or is currently hosting gameplay. You can update a game server status
    from AVAILABLE to UTILIZED, but you can't change the status from UTILIZED to AVAILABLE."""

    AVAILABLE = "AVAILABLE"
    UTILIZED = "UTILIZED"

    __str__ = str.__str__


UtilizationStatusUpdateGameServerInputOrStr: TypeAlias = Annotated[
    UtilizationStatusUpdateGameServerInput | str, open_enum_validator(UtilizationStatusUpdateGameServerInput)
]
