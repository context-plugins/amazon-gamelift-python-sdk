from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonAmazonGameLiftStreamgroupsApi(str, Enum):
    """A short description of the reason that the stream group is in ERROR status. The possible reasons can be one of
    the following: internalError: The request can't process right now because of an issue with the server. Try again
    later. noAvailableInstances: Amazon GameLift Streams does not currently have enough available capacity to fulfill
    your request. Wait a few minutes and retry the request as capacity can shift frequently. You can also try to make
    the request using a different stream class or in another region."""

    INTERNAL_ERROR = "internalError"
    NO_AVAILABLE_INSTANCES = "noAvailableInstances"

    __str__ = str.__str__


StatusReasonAmazonGameLiftStreamgroupsApiOrStr: TypeAlias = Annotated[
    StatusReasonAmazonGameLiftStreamgroupsApi | str, open_enum_validator(StatusReasonAmazonGameLiftStreamgroupsApi)
]
