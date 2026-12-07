from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerGatewayStatusGameSession(str, Enum):
    """Indicates whether player gateway is available for use for this game session. Note, even if a fleet has
    PlayerGatewayMode configured as ENABLED, player gateway might not be available in a specific location. For more
    information about locations where player gateway is supported, see Amazon GameLift Servers service locations.
    Possible values include: ENABLED -- Player gateway is available for routing player connections for this game
    session. DISABLED -- Player gateway is not available for this game session."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


PlayerGatewayStatusGameSessionOrStr: TypeAlias = Annotated[
    PlayerGatewayStatusGameSession | str, open_enum_validator(PlayerGatewayStatusGameSession)
]
