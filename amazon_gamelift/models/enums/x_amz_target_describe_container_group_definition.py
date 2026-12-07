from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeContainerGroupDefinition(str, Enum):
    GAME_LIFT_DESCRIBE_CONTAINER_GROUP_DEFINITION = "GameLift.DescribeContainerGroupDefinition"

    __str__ = str.__str__


XAmzTargetDescribeContainerGroupDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeContainerGroupDefinition | str, open_enum_validator(XAmzTargetDescribeContainerGroupDefinition)
]
