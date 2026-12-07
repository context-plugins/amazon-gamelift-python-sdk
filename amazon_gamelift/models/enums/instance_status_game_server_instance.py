from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceStatusGameServerInstance(str, Enum):
    """Current status of the game server instance"""

    ACTIVE = "ACTIVE"
    DRAINING = "DRAINING"
    SPOT_TERMINATING = "SPOT_TERMINATING"

    __str__ = str.__str__


InstanceStatusGameServerInstanceOrStr: TypeAlias = Annotated[
    InstanceStatusGameServerInstance | str, open_enum_validator(InstanceStatusGameServerInstance)
]
