from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.game_server_ip_protocol_supported import GameServerIpProtocolSupportedOrStr


class PlayerGatewayConfiguration(SdkBaseModel):
    game_server_ip_protocol_supported: Optional[GameServerIpProtocolSupportedOrStr] = Field(
        default=UNSET, alias="GameServerIpProtocolSupported"
    )
    """The IP protocol that your game servers support for player connections through player gateway. If the value is set
    to IPv4, GameLift will install and execute a lightweight IP translation software on fleet instances to receive and
    transform incoming IPv6 traffic to IPv4. If the value is set to DUAL_STACK, the lightweight IP translation software
    will not be installed on fleet instances. DUAL_STACK provides slightly better performance than IPv4."""


class PlayerGatewayConfigurationDict(TypedDict):
    game_server_ip_protocol_supported: NotRequired[GameServerIpProtocolSupportedOrStr]
