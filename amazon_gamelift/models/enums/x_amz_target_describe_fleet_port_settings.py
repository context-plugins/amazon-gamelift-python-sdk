from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetPortSettings(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_PORT_SETTINGS = "GameLift.DescribeFleetPortSettings"

    __str__ = str.__str__


XAmzTargetDescribeFleetPortSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetPortSettings | str, open_enum_validator(XAmzTargetDescribeFleetPortSettings)
]
