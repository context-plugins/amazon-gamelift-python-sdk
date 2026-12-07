from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGameLiftContainerGroupDefinitionApi(str, Enum):
    """Current status of the container group definition resource. Values include: COPYING -- Amazon GameLift Servers is
    in the process of making copies of all container images that are defined in the group. While in this state, the
    resource can't be used to create a container fleet. READY -- Amazon GameLift Servers has copied the registry images
    for all containers that are defined in the group. You can use a container group definition in this status to create
    a container fleet. FAILED -- Amazon GameLift Servers failed to create a valid container group definition resource.
    For more details on the caus"""

    READY = "READY"
    COPYING = "COPYING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonGameLiftContainerGroupDefinitionApiOrStr: TypeAlias = Annotated[
    StatusAmazonGameLiftContainerGroupDefinitionApi | str,
    open_enum_validator(StatusAmazonGameLiftContainerGroupDefinitionApi),
]
