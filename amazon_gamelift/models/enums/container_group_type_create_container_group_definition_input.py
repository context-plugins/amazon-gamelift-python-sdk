from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerGroupTypeCreateContainerGroupDefinitionInput(str, Enum):
    """The type of container group being defined. Container group type determines how Amazon GameLift Servers deploys
    the container group on each fleet instance. Default value: GAME_SERVER"""

    GAME_SERVER = "GAME_SERVER"
    PER_INSTANCE = "PER_INSTANCE"

    __str__ = str.__str__


ContainerGroupTypeCreateContainerGroupDefinitionInputOrStr: TypeAlias = Annotated[
    ContainerGroupTypeCreateContainerGroupDefinitionInput | str,
    open_enum_validator(ContainerGroupTypeCreateContainerGroupDefinitionInput),
]
