from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListBuildsInput(str, Enum):
    """Build status to filter results by. To retrieve all builds, leave this parameter empty. Possible build statuses
    include the following: INITIALIZED -- A new build has been defined, but no files have been uploaded. You cannot
    create fleets for builds that are in this status. When a build is successfully created, the build status is set to
    this value. READY -- The game build has been successfully uploaded. You can now create new fleets for this build.
    FAILED -- The game build upload failed. You cannot create new fleets for this build."""

    INITIALIZED = "INITIALIZED"
    READY = "READY"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusListBuildsInputOrStr: TypeAlias = Annotated[
    StatusListBuildsInput | str, open_enum_validator(StatusListBuildsInput)
]
