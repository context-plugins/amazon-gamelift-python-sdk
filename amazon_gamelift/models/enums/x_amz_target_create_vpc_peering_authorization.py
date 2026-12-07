from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateVpcPeeringAuthorization(str, Enum):
    GAME_LIFT_CREATE_VPC_PEERING_AUTHORIZATION = "GameLift.CreateVpcPeeringAuthorization"

    __str__ = str.__str__


XAmzTargetCreateVpcPeeringAuthorizationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateVpcPeeringAuthorization | str, open_enum_validator(XAmzTargetCreateVpcPeeringAuthorization)
]
