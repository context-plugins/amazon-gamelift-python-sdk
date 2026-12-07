from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateStatusDescribeFleetPortSettingsOutput(str, Enum):
    """The current status of updates to the fleet's port settings in the requested fleet location. A status of
    PENDING_UPDATE indicates that an update was requested for the fleet but has not yet been completed for the
    location."""

    PENDING_UPDATE = "PENDING_UPDATE"

    __str__ = str.__str__


UpdateStatusDescribeFleetPortSettingsOutputOrStr: TypeAlias = Annotated[
    UpdateStatusDescribeFleetPortSettingsOutput | str, open_enum_validator(UpdateStatusDescribeFleetPortSettingsOutput)
]
