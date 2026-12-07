from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewGameSessionProtectionPolicyFleetAttributes(str, Enum):
    """The type of game session protection to set on all new instances that are started in the fleet. This attribute is
    used with fleets where ComputeType is EC2. NoProtection -- The game session can be terminated during a scale-down
    event. FullProtection -- If the game session is in an ACTIVE status, it cannot be terminated during a scale-down
    event."""

    NO_PROTECTION = "NoProtection"
    FULL_PROTECTION = "FullProtection"

    __str__ = str.__str__


NewGameSessionProtectionPolicyFleetAttributesOrStr: TypeAlias = Annotated[
    NewGameSessionProtectionPolicyFleetAttributes | str,
    open_enum_validator(NewGameSessionProtectionPolicyFleetAttributes),
]
