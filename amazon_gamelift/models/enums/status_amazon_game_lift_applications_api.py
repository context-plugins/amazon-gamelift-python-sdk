from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGameLiftApplicationsApi(str, Enum):
    """The current status of the application resource. Possible statuses include the following: INITIALIZED: Amazon
    GameLift Streams has received the request and is initiating the work flow to create an application. PROCESSING: The
    create application work flow is in process. Amazon GameLift Streams is copying the content and caching for future
    deployment in a stream group. READY: The application is ready to deploy in a stream group. ERROR: An error occurred
    when setting up the application. For more information about the error, call GetApplication and refer to
    StatusReason. DELETING: Amazon GameLift S"""

    INITIALIZED = "INITIALIZED"
    PROCESSING = "PROCESSING"
    READY = "READY"
    DELETING = "DELETING"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusAmazonGameLiftApplicationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonGameLiftApplicationsApi | str, open_enum_validator(StatusAmazonGameLiftApplicationsApi)
]
