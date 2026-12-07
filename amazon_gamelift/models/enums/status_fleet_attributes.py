from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFleetAttributes(str, Enum):
    """Current status of the fleet. Possible fleet statuses include the following: NEW -- A new fleet resource has been
    defined and Amazon GameLift Servers has started creating the fleet. Desired instances is set to 1.
    DOWNLOADING/VALIDATING/BUILDING -- Amazon GameLift Servers is downloading the game server build, running install
    scripts, and then validating the build files. When complete, Amazon GameLift Servers launches a fleet instance.
    ACTIVATING -- Amazon GameLift Servers is launching a game server process and testing its connectivity with the
    Amazon GameLift Servers service. ACTIVE -- The fleet"""

    NEW = "NEW"
    DOWNLOADING = "DOWNLOADING"
    VALIDATING = "VALIDATING"
    BUILDING = "BUILDING"
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    ERROR = "ERROR"
    TERMINATED = "TERMINATED"
    NOT_FOUND = "NOT_FOUND"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusFleetAttributesOrStr: TypeAlias = Annotated[
    StatusFleetAttributes | str, open_enum_validator(StatusFleetAttributes)
]
