from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputeStatus(str, Enum):
    """Current status of the compute. A compute must have an ACTIVE status to host game sessions. Valid values include
    PENDING, ACTIVE, TERMINATING, and IMPAIRED. While the ComputeStatus enum type is valid for Container based servers,
    the result may also include other non-enumerated string values such as "Active" for fleets which are not
    Container-based."""

    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    TERMINATING = "TERMINATING"
    IMPAIRED = "IMPAIRED"

    __str__ = str.__str__


ComputeStatusOrStr: TypeAlias = Annotated[ComputeStatus | str, open_enum_validator(ComputeStatus)]
