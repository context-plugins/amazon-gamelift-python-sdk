from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdatinglocations(str, Enum):
    """The current status of the stream group resource. Possible statuses include the following: ACTIVATING: The stream
    group is deploying and isn't ready to host streams. ACTIVE: The stream group is ready to host streams.
    ACTIVE_WITH_ERRORS: One or more locations in the stream group are in an error state. Verify the details of
    individual locations and remove any locations which are in error. DELETING: Amazon GameLift Streams is in the
    process of deleting the stream group. ERROR: An error occurred when the stream group deployed. See StatusReason
    (returned by CreateStreamGroup, GetStreamGroup, and Upd"""

    ACTIVATING = "ACTIVATING"
    UPDATING_LOCATIONS = "UPDATING_LOCATIONS"
    ACTIVE = "ACTIVE"
    ACTIVE_WITH_ERRORS = "ACTIVE_WITH_ERRORS"
    ERROR = "ERROR"
    DELETING = "DELETING"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusUpdatinglocationsOrStr: TypeAlias = Annotated[
    StatusUpdatinglocations | str, open_enum_validator(StatusUpdatinglocations)
]
