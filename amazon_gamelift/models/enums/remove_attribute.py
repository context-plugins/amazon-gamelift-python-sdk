from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RemoveAttribute(str, Enum):
    PER_INSTANCE_CONTAINER_GROUP_DEFINITION = "PER_INSTANCE_CONTAINER_GROUP_DEFINITION"

    __str__ = str.__str__


RemoveAttributeOrStr: TypeAlias = Annotated[RemoveAttribute | str, open_enum_validator(RemoveAttribute)]
