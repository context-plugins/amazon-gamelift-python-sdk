from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerSessionCreationPolicyUpdateGameSessionInput(str, Enum):
    """A policy that determines whether the game session is accepting new players."""

    ACCEPT_ALL = "ACCEPT_ALL"
    DENY_ALL = "DENY_ALL"

    __str__ = str.__str__


PlayerSessionCreationPolicyUpdateGameSessionInputOrStr: TypeAlias = Annotated[
    PlayerSessionCreationPolicyUpdateGameSessionInput | str,
    open_enum_validator(PlayerSessionCreationPolicyUpdateGameSessionInput),
]
