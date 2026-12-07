from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerGatewayModeCreateContainerFleetInput(str, Enum):
    """Configures player gateway for your fleet. Player gateway provides benefits such as DDoS protection by rate
    limiting and validating traffic before it reaches game servers, hiding game server IP addresses from players, and
    providing updated endpoints when relay endpoints become unhealthy. How it works: When enabled, game clients connect
    to relay endpoints instead of to your game servers. Player gateway validates player gateway tokens and routes
    traffic to the appropriate game server. Your game backend calls GetPlayerConnectionDetails to retrieve relay
    endpoints and player gateway tokens for your"""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"
    REQUIRED = "REQUIRED"

    __str__ = str.__str__


PlayerGatewayModeCreateContainerFleetInputOrStr: TypeAlias = Annotated[
    PlayerGatewayModeCreateContainerFleetInput | str, open_enum_validator(PlayerGatewayModeCreateContainerFleetInput)
]
