from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonGameLiftContainerFleetApi(str, Enum):
    GAME_LIFT_CREATE_CONTAINER_FLEET = "GameLift.CreateContainerFleet"

    __str__ = str.__str__


XAmzTargetAmazonGameLiftContainerFleetApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonGameLiftContainerFleetApi | str, open_enum_validator(XAmzTargetAmazonGameLiftContainerFleetApi)
]
