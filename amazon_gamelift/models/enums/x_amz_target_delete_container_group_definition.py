from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteContainerGroupDefinition(str, Enum):
    GAME_LIFT_DELETE_CONTAINER_GROUP_DEFINITION = "GameLift.DeleteContainerGroupDefinition"

    __str__ = str.__str__


XAmzTargetDeleteContainerGroupDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteContainerGroupDefinition | str, open_enum_validator(XAmzTargetDeleteContainerGroupDefinition)
]
