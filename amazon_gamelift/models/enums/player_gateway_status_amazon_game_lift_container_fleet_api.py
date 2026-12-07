from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerGatewayStatusAmazonGameLiftContainerFleetApi(str, Enum):
    """The current status of player gateway in this location for this container fleet. Note, even if a container fleet
    has PlayerGatewayMode configured as ENABLED, player gateway might not be available in a specific location. For more
    information about locations where player gateway is supported, see Amazon GameLift Servers service locations.
    Possible values include: ENABLED -- Player gateway is available for this container fleet location. DISABLED --
    Player gateway is not available for this container fleet location."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


PlayerGatewayStatusAmazonGameLiftContainerFleetApiOrStr: TypeAlias = Annotated[
    PlayerGatewayStatusAmazonGameLiftContainerFleetApi | str,
    open_enum_validator(PlayerGatewayStatusAmazonGameLiftContainerFleetApi),
]
