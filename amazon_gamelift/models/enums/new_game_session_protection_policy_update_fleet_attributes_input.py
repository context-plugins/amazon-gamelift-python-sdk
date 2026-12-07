from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewGameSessionProtectionPolicyUpdateFleetAttributesInput(str, Enum):
    """The game session protection policy to apply to all new game sessions created in this fleet. Game sessions that
    already exist are not affected. You can set protection for individual game sessions using UpdateGameSession .
    NoProtection -- The game session can be terminated during a scale-down event. FullProtection -- If the game session
    is in an ACTIVE status, it cannot be terminated during a scale-down event."""

    NO_PROTECTION = "NoProtection"
    FULL_PROTECTION = "FullProtection"

    __str__ = str.__str__


NewGameSessionProtectionPolicyUpdateFleetAttributesInputOrStr: TypeAlias = Annotated[
    NewGameSessionProtectionPolicyUpdateFleetAttributesInput | str,
    open_enum_validator(NewGameSessionProtectionPolicyUpdateFleetAttributesInput),
]
