from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusContainerFleetLocationAttributes(str, Enum):
    """The status of fleet activity in the location. PENDING -- A new container fleet has been requested. CREATING -- A
    new container fleet resource is being created. CREATED -- A new container fleet resource has been created. No fleet
    instances have been deployed. ACTIVATING -- New container fleet instances are being deployed. ACTIVE -- The
    container fleet has been deployed and is ready to host game sessions. UPDATING -- The container fleet is being
    updated. A deployment is in progress. EXPIRED -- The container fleet has been expired. The fleet is scaled down to
    zero instances and cannot host new ga"""

    PENDING = "PENDING"
    CREATING = "CREATING"
    CREATED = "CREATED"
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusContainerFleetLocationAttributesOrStr: TypeAlias = Annotated[
    StatusContainerFleetLocationAttributes | str, open_enum_validator(StatusContainerFleetLocationAttributes)
]
