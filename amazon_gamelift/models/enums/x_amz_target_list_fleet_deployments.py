from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFleetDeployments(str, Enum):
    GAME_LIFT_LIST_FLEET_DEPLOYMENTS = "GameLift.ListFleetDeployments"

    __str__ = str.__str__


XAmzTargetListFleetDeploymentsOrStr: TypeAlias = Annotated[
    XAmzTargetListFleetDeployments | str, open_enum_validator(XAmzTargetListFleetDeployments)
]
