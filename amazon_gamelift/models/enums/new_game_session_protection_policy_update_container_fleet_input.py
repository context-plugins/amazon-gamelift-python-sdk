from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewGameSessionProtectionPolicyUpdateContainerFleetInput(str, Enum):
    """The game session protection policy to apply to all new game sessions that are started in this fleet. Game
    sessions that already exist are not affected."""

    NO_PROTECTION = "NoProtection"
    FULL_PROTECTION = "FullProtection"

    __str__ = str.__str__


NewGameSessionProtectionPolicyUpdateContainerFleetInputOrStr: TypeAlias = Annotated[
    NewGameSessionProtectionPolicyUpdateContainerFleetInput | str,
    open_enum_validator(NewGameSessionProtectionPolicyUpdateContainerFleetInput),
]
