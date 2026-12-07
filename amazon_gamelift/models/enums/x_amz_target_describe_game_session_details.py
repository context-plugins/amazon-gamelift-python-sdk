from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGameSessionDetails(str, Enum):
    GAME_LIFT_DESCRIBE_GAME_SESSION_DETAILS = "GameLift.DescribeGameSessionDetails"

    __str__ = str.__str__


XAmzTargetDescribeGameSessionDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGameSessionDetails | str, open_enum_validator(XAmzTargetDescribeGameSessionDetails)
]
