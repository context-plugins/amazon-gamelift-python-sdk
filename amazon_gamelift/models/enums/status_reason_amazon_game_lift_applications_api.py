from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonAmazonGameLiftApplicationsApi(str, Enum):
    """A short description of the status reason when the application is in ERROR status."""

    INTERNAL_ERROR = "internalError"
    ACCESS_DENIED = "accessDenied"
    SOURCE_MODIFIED = "sourceModified"

    __str__ = str.__str__


StatusReasonAmazonGameLiftApplicationsApiOrStr: TypeAlias = Annotated[
    StatusReasonAmazonGameLiftApplicationsApi | str, open_enum_validator(StatusReasonAmazonGameLiftApplicationsApi)
]
