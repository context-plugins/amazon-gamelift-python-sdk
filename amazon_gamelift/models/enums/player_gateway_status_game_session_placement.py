from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerGatewayStatusGameSessionPlacement(str, Enum):
    """The current status of player gateway for the game session placement. Note, even if a fleet has PlayerGatewayMode
    configured as ENABLED, player gateway might not be available in a specific location. For more information about
    locations where player gateway is supported, see Amazon GameLift Servers service locations. Possible values include:
    ENABLED -- Player gateway is available for this game session placement. DISABLED -- Player gateway is not available
    for this game session placement."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


PlayerGatewayStatusGameSessionPlacementOrStr: TypeAlias = Annotated[
    PlayerGatewayStatusGameSessionPlacement | str, open_enum_validator(PlayerGatewayStatusGameSessionPlacement)
]
