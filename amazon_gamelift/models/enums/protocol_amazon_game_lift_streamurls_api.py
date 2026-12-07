from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonGameLiftStreamurlsApi(str, Enum):
    """The data transport protocol used for stream sessions started from this stream URL."""

    WEB_RTC = "WebRTC"

    __str__ = str.__str__


ProtocolAmazonGameLiftStreamurlsApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonGameLiftStreamurlsApi | str, open_enum_validator(ProtocolAmazonGameLiftStreamurlsApi)
]
