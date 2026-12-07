from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateStatus(str, Enum):
    """The status of fleet activity updates to the location. The status PENDING_UPDATE indicates that StopFleetActions
    or StartFleetActions has been requested but the update has not yet been completed for the location."""

    PENDING_UPDATE = "PENDING_UPDATE"

    __str__ = str.__str__


UpdateStatusOrStr: TypeAlias = Annotated[UpdateStatus | str, open_enum_validator(UpdateStatus)]
