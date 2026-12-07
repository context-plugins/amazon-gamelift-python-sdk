from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GameServerProtectionPolicy(str, Enum):
    """A flag that indicates whether instances in the game server group are protected from early termination.
    Unprotected instances that have active game servers running might be terminated during a scale-down event, causing
    players to be dropped from the game. Protected instances cannot be terminated while there are active game servers
    running except in the event of a forced game server group deletion. An exception to this is with Spot Instances,
    which can be terminated by Amazon Web Services regardless of protection status. This property is set to
    NO_PROTECTION by default."""

    NO_PROTECTION = "NO_PROTECTION"
    FULL_PROTECTION = "FULL_PROTECTION"

    __str__ = str.__str__


GameServerProtectionPolicyOrStr: TypeAlias = Annotated[
    GameServerProtectionPolicy | str, open_enum_validator(GameServerProtectionPolicy)
]
