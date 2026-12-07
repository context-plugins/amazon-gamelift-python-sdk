from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReplicationStatus(str, Enum):
    """The current status of the replication process."""

    REPLICATING = "REPLICATING"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


StatusReplicationStatusOrStr: TypeAlias = Annotated[
    StatusReplicationStatus | str, open_enum_validator(StatusReplicationStatus)
]
