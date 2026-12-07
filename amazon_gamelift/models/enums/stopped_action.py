from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StoppedAction(str, Enum):
    AUTO_SCALING = "AUTO_SCALING"

    __str__ = str.__str__


StoppedActionOrStr: TypeAlias = Annotated[StoppedAction | str, open_enum_validator(StoppedAction)]
