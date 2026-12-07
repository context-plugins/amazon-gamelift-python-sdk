from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerGroupTypeDescribeContainerGroupPortMappingsInput(str, Enum):
    """The type of container group to retrieve port mappings for. GAME_SERVER -- Get port mappings for a game server
    container group. PER_INSTANCE -- Get port mappings for a per-instance container group."""

    GAME_SERVER = "GAME_SERVER"
    PER_INSTANCE = "PER_INSTANCE"

    __str__ = str.__str__


ContainerGroupTypeDescribeContainerGroupPortMappingsInputOrStr: TypeAlias = Annotated[
    ContainerGroupTypeDescribeContainerGroupPortMappingsInput | str,
    open_enum_validator(ContainerGroupTypeDescribeContainerGroupPortMappingsInput),
]
