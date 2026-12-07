from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeleteOption(str, Enum):
    """The type of delete to perform. Options include the following: SAFE_DELETE – (default) Terminates the game server
    group and Amazon EC2 Auto Scaling group only when it has no game servers that are in UTILIZED status. FORCE_DELETE –
    Terminates the game server group, including all active game servers regardless of their utilization status, and the
    Amazon EC2 Auto Scaling group. RETAIN – Does a safe delete of the game server group but retains the Amazon EC2 Auto
    Scaling group as is."""

    SAFE_DELETE = "SAFE_DELETE"
    FORCE_DELETE = "FORCE_DELETE"
    RETAIN = "RETAIN"

    __str__ = str.__str__


DeleteOptionOrStr: TypeAlias = Annotated[DeleteOption | str, open_enum_validator(DeleteOption)]
