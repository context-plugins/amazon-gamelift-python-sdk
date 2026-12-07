from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRuntimeConfiguration(str, Enum):
    GAME_LIFT_DESCRIBE_RUNTIME_CONFIGURATION = "GameLift.DescribeRuntimeConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeRuntimeConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRuntimeConfiguration | str, open_enum_validator(XAmzTargetDescribeRuntimeConfiguration)
]
