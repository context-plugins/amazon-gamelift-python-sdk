from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGameLiftStreamurlsApi(str, Enum):
    """The current status of the stream URL. Possible statuses include the following: ACTIVE: The stream URL is valid
    and can start stream sessions. EXPIRED: The stream URL has passed its expiration time and can no longer start stream
    sessions. REVOKED: The stream URL was revoked and can no longer start stream sessions. LIMIT_REACHED: The stream URL
    has been used the maximum number of times and can no longer start stream sessions."""

    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    REVOKED = "REVOKED"
    LIMIT_REACHED = "LIMIT_REACHED"

    __str__ = str.__str__


StatusAmazonGameLiftStreamurlsApiOrStr: TypeAlias = Annotated[
    StatusAmazonGameLiftStreamurlsApi | str, open_enum_validator(StatusAmazonGameLiftStreamurlsApi)
]
