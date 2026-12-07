from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateStatusScalingPolicy(str, Enum):
    """The current status of the fleet's scaling policies in a requested fleet location. The status PENDING_UPDATE
    indicates that an update was requested for the fleet but has not yet been completed for the location."""

    PENDING_UPDATE = "PENDING_UPDATE"

    __str__ = str.__str__


UpdateStatusScalingPolicyOrStr: TypeAlias = Annotated[
    UpdateStatusScalingPolicy | str, open_enum_validator(UpdateStatusScalingPolicy)
]
