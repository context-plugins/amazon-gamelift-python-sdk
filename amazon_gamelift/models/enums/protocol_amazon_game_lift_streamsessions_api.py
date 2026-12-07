from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonGameLiftStreamsessionsApi(str, Enum):
    """The data transfer protocol in use with the stream session."""

    WEB_RTC = "WebRTC"

    __str__ = str.__str__


ProtocolAmazonGameLiftStreamsessionsApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonGameLiftStreamsessionsApi | str, open_enum_validator(ProtocolAmazonGameLiftStreamsessionsApi)
]
