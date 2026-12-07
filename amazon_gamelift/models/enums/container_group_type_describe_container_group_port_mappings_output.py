from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerGroupTypeDescribeContainerGroupPortMappingsOutput(str, Enum):
    """The type of container group that was specified in the request. Valid values are GAME_SERVER or PER_INSTANCE."""

    GAME_SERVER = "GAME_SERVER"
    PER_INSTANCE = "PER_INSTANCE"

    __str__ = str.__str__


ContainerGroupTypeDescribeContainerGroupPortMappingsOutputOrStr: TypeAlias = Annotated[
    ContainerGroupTypeDescribeContainerGroupPortMappingsOutput | str,
    open_enum_validator(ContainerGroupTypeDescribeContainerGroupPortMappingsOutput),
]
