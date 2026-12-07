from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContainerGroupDefinitions(str, Enum):
    GAME_LIFT_LIST_CONTAINER_GROUP_DEFINITIONS = "GameLift.ListContainerGroupDefinitions"

    __str__ = str.__str__


XAmzTargetListContainerGroupDefinitionsOrStr: TypeAlias = Annotated[
    XAmzTargetListContainerGroupDefinitions | str, open_enum_validator(XAmzTargetListContainerGroupDefinitions)
]
