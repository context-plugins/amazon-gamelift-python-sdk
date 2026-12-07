from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtectionStrategy(str, Enum):
    """Determines how fleet deployment activity affects active game sessions on the fleet. A protected game session
    can't be terminated while it's active; a fleet sets the default protection for its new game sessions with
    NewGameSessionProtectionPolicy. WITH_PROTECTION -- The deployment honors game session protection, and delays actions
    that would interrupt a protected active game session until the game session ends. IGNORE_PROTECTION -- The
    deployment replaces containers regardless of game session activity, including active game sessions. This option is
    useful during development and testing. This se"""

    WITH_PROTECTION = "WITH_PROTECTION"
    IGNORE_PROTECTION = "IGNORE_PROTECTION"

    __str__ = str.__str__


ProtectionStrategyOrStr: TypeAlias = Annotated[ProtectionStrategy | str, open_enum_validator(ProtectionStrategy)]
