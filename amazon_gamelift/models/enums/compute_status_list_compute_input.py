from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputeStatusListComputeInput(str, Enum):
    """The status of computes in a managed container fleet, based on the success of the latest update deployment. ACTIVE
    -- The compute is deployed with the correct container definitions. It is ready to process game servers and host game
    sessions. IMPAIRED -- An update deployment to the compute failed, and the compute is deployed with incorrect
    container definitions."""

    ACTIVE = "ACTIVE"
    IMPAIRED = "IMPAIRED"

    __str__ = str.__str__


ComputeStatusListComputeInputOrStr: TypeAlias = Annotated[
    ComputeStatusListComputeInput | str, open_enum_validator(ComputeStatusListComputeInput)
]
