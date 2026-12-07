from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRequestUploadCredentials(str, Enum):
    GAME_LIFT_REQUEST_UPLOAD_CREDENTIALS = "GameLift.RequestUploadCredentials"

    __str__ = str.__str__


XAmzTargetRequestUploadCredentialsOrStr: TypeAlias = Annotated[
    XAmzTargetRequestUploadCredentials | str, open_enum_validator(XAmzTargetRequestUploadCredentials)
]
