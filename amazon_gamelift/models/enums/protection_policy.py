from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtectionPolicy(str, Enum):
    """Current status of protection for the game session. NoProtection -- The game session can be terminated during a
    scale-down event. FullProtection -- If the game session is in an ACTIVE status, it cannot be terminated during a
    scale-down event."""

    NO_PROTECTION = "NoProtection"
    FULL_PROTECTION = "FullProtection"

    __str__ = str.__str__


ProtectionPolicyOrStr: TypeAlias = Annotated[ProtectionPolicy | str, open_enum_validator(ProtectionPolicy)]
