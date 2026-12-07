from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceStatus(str, Enum):
    ACTIVE = "ACTIVE"
    DRAINING = "DRAINING"

    __str__ = str.__str__


InstanceStatusOrStr: TypeAlias = Annotated[InstanceStatus | str, open_enum_validator(InstanceStatus)]
