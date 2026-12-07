from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeContainerGroupPortMappings(str, Enum):
    GAME_LIFT_DESCRIBE_CONTAINER_GROUP_PORT_MAPPINGS = "GameLift.DescribeContainerGroupPortMappings"

    __str__ = str.__str__


XAmzTargetDescribeContainerGroupPortMappingsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeContainerGroupPortMappings | str,
    open_enum_validator(XAmzTargetDescribeContainerGroupPortMappings),
]
