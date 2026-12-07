from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGameLiftOperationsApi(str, Enum):
    """This value is set of locations, including their name, current status, and capacities. A location can be in one of
    the following states: ACTIVATING: Amazon GameLift Streams is preparing the location. You cannot stream from, scale
    the capacity of, or remove this location yet. ACTIVE: The location is provisioned with initial capacity. You can now
    stream from, scale the capacity of, or remove this location. ERROR: Amazon GameLift Streams failed to set up this
    location. The StatusReason field describes the error. You can remove this location and try to add it again.
    REMOVING: Amazon GameLift Stream"""

    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    ERROR = "ERROR"
    REMOVING = "REMOVING"

    __str__ = str.__str__


StatusAmazonGameLiftOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonGameLiftOperationsApi | str, open_enum_validator(StatusAmazonGameLiftOperationsApi)
]
