from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerGatewayModeAmazonGameLiftContainerFleetApi(str, Enum):
    """Indicates whether player gateway is enabled for this container fleet. Player gateway provides benefits such as
    DDoS protection with negligible impact to latency. If ENABLED or REQUIRED, game clients can use player gateway to
    connect with the game server. If DISABLED, game clients cannot use player gateway. Instead, they have to directly
    connect to the game server."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"
    REQUIRED = "REQUIRED"

    __str__ = str.__str__


PlayerGatewayModeAmazonGameLiftContainerFleetApiOrStr: TypeAlias = Annotated[
    PlayerGatewayModeAmazonGameLiftContainerFleetApi | str,
    open_enum_validator(PlayerGatewayModeAmazonGameLiftContainerFleetApi),
]
