from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAlias(str, Enum):
    GAME_LIFT_DESCRIBE_ALIAS = "GameLift.DescribeAlias"

    __str__ = str.__str__


XAmzTargetDescribeAliasOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAlias | str, open_enum_validator(XAmzTargetDescribeAlias)
]
