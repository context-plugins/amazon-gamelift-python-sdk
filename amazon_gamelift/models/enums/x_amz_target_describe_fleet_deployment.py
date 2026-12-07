from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetDeployment(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_DEPLOYMENT = "GameLift.DescribeFleetDeployment"

    __str__ = str.__str__


XAmzTargetDescribeFleetDeploymentOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetDeployment | str, open_enum_validator(XAmzTargetDescribeFleetDeployment)
]
