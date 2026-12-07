from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMatchBackfill(str, Enum):
    GAME_LIFT_START_MATCH_BACKFILL = "GameLift.StartMatchBackfill"

    __str__ = str.__str__


XAmzTargetStartMatchBackfillOrStr: TypeAlias = Annotated[
    XAmzTargetStartMatchBackfill | str, open_enum_validator(XAmzTargetStartMatchBackfill)
]
