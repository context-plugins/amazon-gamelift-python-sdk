from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonGameLiftContainerGroupDefinitionApi(str, Enum):
    GAME_LIFT_CREATE_CONTAINER_GROUP_DEFINITION = "GameLift.CreateContainerGroupDefinition"

    __str__ = str.__str__


XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonGameLiftContainerGroupDefinitionApi | str,
    open_enum_validator(XAmzTargetAmazonGameLiftContainerGroupDefinitionApi),
]
