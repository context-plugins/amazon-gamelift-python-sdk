from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGameLiftStreamsessionsApi(str, Enum):
    """The result of the ExportStreamSessionFiles operation."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    PENDING = "PENDING"

    __str__ = str.__str__


StatusAmazonGameLiftStreamsessionsApiOrStr: TypeAlias = Annotated[
    StatusAmazonGameLiftStreamsessionsApi | str, open_enum_validator(StatusAmazonGameLiftStreamsessionsApi)
]
