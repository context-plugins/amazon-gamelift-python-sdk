from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerGatewayStatusGameSessionConnectionInfo(str, Enum):
    """The current status of player gateway for the game session. Note, even if a fleet has PlayerGatewayMode configured
    as ENABLED, player gateway might not be available in a specific location. For more information about locations where
    player gateway is supported, see supported locations. Possible values include: ENABLED -- Player gateway is
    available for this game session. DISABLED -- Player gateway is not available for this game session."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


PlayerGatewayStatusGameSessionConnectionInfoOrStr: TypeAlias = Annotated[
    PlayerGatewayStatusGameSessionConnectionInfo | str,
    open_enum_validator(PlayerGatewayStatusGameSessionConnectionInfo),
]
