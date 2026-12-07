from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Condition(str, Enum):
    """The condition that the dependency container must reach before the dependent container can start. Valid conditions
    include: START - The dependency container must have started. COMPLETE - The dependency container has run to
    completion (exits). Use this condition with nonessential containers, such as those that run a script and then exit.
    The dependency container can't be an essential container. SUCCESS - The dependency container has run to completion
    and exited with a zero status. The dependency container can't be an essential container. HEALTHY - The dependency
    container has passed its Docker h"""

    START = "START"
    COMPLETE = "COMPLETE"
    SUCCESS = "SUCCESS"
    HEALTHY = "HEALTHY"

    __str__ = str.__str__


ConditionOrStr: TypeAlias = Annotated[Condition | str, open_enum_validator(Condition)]
