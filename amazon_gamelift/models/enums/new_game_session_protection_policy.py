from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewGameSessionProtectionPolicy(str, Enum):
    """The status of termination protection for active game sessions on the fleet. By default, this property is set to
    NoProtection. You can also set game session protection for an individual game session by calling UpdateGameSession.
    NoProtection - Game sessions can be terminated during active gameplay as a result of a scale-down event.
    FullProtection - Game sessions in ACTIVE status cannot be terminated during a scale-down event."""

    NO_PROTECTION = "NoProtection"
    FULL_PROTECTION = "FullProtection"

    __str__ = str.__str__


NewGameSessionProtectionPolicyOrStr: TypeAlias = Annotated[
    NewGameSessionProtectionPolicy | str, open_enum_validator(NewGameSessionProtectionPolicy)
]
