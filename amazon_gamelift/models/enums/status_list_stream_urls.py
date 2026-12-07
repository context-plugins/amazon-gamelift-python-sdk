from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListStreamUrls(str, Enum):
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    REVOKED = "REVOKED"
    LIMIT_REACHED = "LIMIT_REACHED"

    __str__ = str.__str__


StatusListStreamUrlsOrStr: TypeAlias = Annotated[StatusListStreamUrls | str, open_enum_validator(StatusListStreamUrls)]
