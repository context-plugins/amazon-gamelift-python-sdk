from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerGroupType(str, Enum):
    """The type of container group. Container group type determines how Amazon GameLift Servers deploys the container
    group on each fleet instance."""

    GAME_SERVER = "GAME_SERVER"
    PER_INSTANCE = "PER_INSTANCE"

    __str__ = str.__str__


ContainerGroupTypeOrStr: TypeAlias = Annotated[ContainerGroupType | str, open_enum_validator(ContainerGroupType)]
