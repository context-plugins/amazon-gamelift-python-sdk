from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetComputeAuthToken(str, Enum):
    GAME_LIFT_GET_COMPUTE_AUTH_TOKEN = "GameLift.GetComputeAuthToken"

    __str__ = str.__str__


XAmzTargetGetComputeAuthTokenOrStr: TypeAlias = Annotated[
    XAmzTargetGetComputeAuthToken | str, open_enum_validator(XAmzTargetGetComputeAuthToken)
]
