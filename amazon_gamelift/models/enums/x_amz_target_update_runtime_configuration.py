from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRuntimeConfiguration(str, Enum):
    GAME_LIFT_UPDATE_RUNTIME_CONFIGURATION = "GameLift.UpdateRuntimeConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateRuntimeConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRuntimeConfiguration | str, open_enum_validator(XAmzTargetUpdateRuntimeConfiguration)
]
