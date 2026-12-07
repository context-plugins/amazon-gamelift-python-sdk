from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContainerGroupDefinitionVersions(str, Enum):
    GAME_LIFT_LIST_CONTAINER_GROUP_DEFINITION_VERSIONS = "GameLift.ListContainerGroupDefinitionVersions"

    __str__ = str.__str__


XAmzTargetListContainerGroupDefinitionVersionsOrStr: TypeAlias = Annotated[
    XAmzTargetListContainerGroupDefinitionVersions | str,
    open_enum_validator(XAmzTargetListContainerGroupDefinitionVersions),
]
