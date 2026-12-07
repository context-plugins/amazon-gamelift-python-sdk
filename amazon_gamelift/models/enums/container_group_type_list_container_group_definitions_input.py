from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerGroupTypeListContainerGroupDefinitionsInput(str, Enum):
    """The type of container group to retrieve. Container group type determines how Amazon GameLift Servers deploys the
    container group on each fleet instance."""

    GAME_SERVER = "GAME_SERVER"
    PER_INSTANCE = "PER_INSTANCE"

    __str__ = str.__str__


ContainerGroupTypeListContainerGroupDefinitionsInputOrStr: TypeAlias = Annotated[
    ContainerGroupTypeListContainerGroupDefinitionsInput | str,
    open_enum_validator(ContainerGroupTypeListContainerGroupDefinitionsInput),
]
