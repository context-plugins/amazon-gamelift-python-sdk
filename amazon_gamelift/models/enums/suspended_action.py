from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SuspendedAction(str, Enum):
    REPLACE_INSTANCE_TYPES = "REPLACE_INSTANCE_TYPES"

    __str__ = str.__str__


SuspendedActionOrStr: TypeAlias = Annotated[SuspendedAction | str, open_enum_validator(SuspendedAction)]
