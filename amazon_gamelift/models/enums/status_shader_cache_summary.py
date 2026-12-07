from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusShaderCacheSummary(str, Enum):
    """The current status of the shader cache. Possible statuses include the following: INITIALIZED: Amazon GameLift
    Streams received the request and is preparing the shader cache. PROCESSING: Amazon GameLift Streams is replicating
    the shader cache to the streaming locations in the associated stream groups. READY: The shader cache is replicated
    and available for use in stream sessions. DELETING: Amazon GameLift Streams is deleting the shader cache. ERROR: An
    error occurred during shader cache processing. Create a new shader cache to try again."""

    INITIALIZED = "INITIALIZED"
    PROCESSING = "PROCESSING"
    READY = "READY"
    DELETING = "DELETING"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusShaderCacheSummaryOrStr: TypeAlias = Annotated[
    StatusShaderCacheSummary | str, open_enum_validator(StatusShaderCacheSummary)
]
