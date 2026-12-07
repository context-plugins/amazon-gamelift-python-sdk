from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerGatewayMode(str, Enum):
    """Configures player gateway for your fleet. Player gateway provides benefits such as DDoS protection by rate
    limiting and validating traffic before it reaches game servers, hiding game server IP addresses from players, and
    providing updated endpoints when relay endpoints become unhealthy. Note, player gateway is only available for fleets
    using server SDK 5.x or later game server builds. How it works: When enabled, game clients connect to relay
    endpoints instead of to your game servers. Player gateway validates player gateway tokens and routes traffic to the
    appropriate game server. Your game bac"""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"
    REQUIRED = "REQUIRED"

    __str__ = str.__str__


PlayerGatewayModeOrStr: TypeAlias = Annotated[PlayerGatewayMode | str, open_enum_validator(PlayerGatewayMode)]
