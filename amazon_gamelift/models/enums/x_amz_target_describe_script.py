from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeScript(str, Enum):
    GAME_LIFT_DESCRIBE_SCRIPT = "GameLift.DescribeScript"

    __str__ = str.__str__


XAmzTargetDescribeScriptOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeScript | str, open_enum_validator(XAmzTargetDescribeScript)
]
