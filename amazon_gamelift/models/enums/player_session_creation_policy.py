from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlayerSessionCreationPolicy(str, Enum):
    """Indicates whether the game session is accepting new players."""

    ACCEPT_ALL = "ACCEPT_ALL"
    DENY_ALL = "DENY_ALL"

    __str__ = str.__str__


PlayerSessionCreationPolicyOrStr: TypeAlias = Annotated[
    PlayerSessionCreationPolicy | str, open_enum_validator(PlayerSessionCreationPolicy)
]
