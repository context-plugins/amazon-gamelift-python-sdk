from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewGameSessionProtectionPolicyCreateContainerFleetInput(str, Enum):
    """Determines whether Amazon GameLift Servers can shut down game sessions on the fleet that are actively running and
    hosting players. Amazon GameLift Servers might prompt an instance shutdown when scaling down fleet capacity or when
    retiring unhealthy instances. You can also set game session protection for individual game sessions using
    UpdateGameSession. NoProtection -- Game sessions can be shut down during active gameplay. FullProtection -- Game
    sessions in ACTIVE status can't be shut down. By default, this property is set to NoProtection."""

    NO_PROTECTION = "NoProtection"
    FULL_PROTECTION = "FullProtection"

    __str__ = str.__str__


NewGameSessionProtectionPolicyCreateContainerFleetInputOrStr: TypeAlias = Annotated[
    NewGameSessionProtectionPolicyCreateContainerFleetInput | str,
    open_enum_validator(NewGameSessionProtectionPolicyCreateContainerFleetInput),
]
