from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContainerGroupDefinition(str, Enum):
    GAME_LIFT_UPDATE_CONTAINER_GROUP_DEFINITION = "GameLift.UpdateContainerGroupDefinition"

    __str__ = str.__str__


XAmzTargetUpdateContainerGroupDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContainerGroupDefinition | str, open_enum_validator(XAmzTargetUpdateContainerGroupDefinition)
]
