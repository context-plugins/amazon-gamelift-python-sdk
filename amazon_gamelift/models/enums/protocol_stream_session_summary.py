from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolStreamSessionSummary(str, Enum):
    """The data transfer protocol in use with the stream session."""

    WEB_RTC = "WebRTC"

    __str__ = str.__str__


ProtocolStreamSessionSummaryOrStr: TypeAlias = Annotated[
    ProtocolStreamSessionSummary | str, open_enum_validator(ProtocolStreamSessionSummary)
]
