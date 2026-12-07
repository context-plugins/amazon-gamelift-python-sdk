from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GameServerIpProtocolSupported(str, Enum):
    """The IP protocol that your game servers support for player connections through player gateway. If the value is set
    to IPv4, GameLift will install and execute a lightweight IP translation software on fleet instances to receive and
    transform incoming IPv6 traffic to IPv4. If the value is set to DUAL_STACK, the lightweight IP translation software
    will not be installed on fleet instances. DUAL_STACK provides slightly better performance than IPv4."""

    I_PV4 = "IPv4"
    DUAL_STACK = "DUAL_STACK"

    __str__ = str.__str__


GameServerIpProtocolSupportedOrStr: TypeAlias = Annotated[
    GameServerIpProtocolSupported | str, open_enum_validator(GameServerIpProtocolSupported)
]
