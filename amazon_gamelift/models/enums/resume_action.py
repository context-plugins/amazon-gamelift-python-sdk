from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResumeAction(str, Enum):
    REPLACE_INSTANCE_TYPES = "REPLACE_INSTANCE_TYPES"

    __str__ = str.__str__


ResumeActionOrStr: TypeAlias = Annotated[ResumeAction | str, open_enum_validator(ResumeAction)]
