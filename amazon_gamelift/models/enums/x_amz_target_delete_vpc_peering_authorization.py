from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteVpcPeeringAuthorization(str, Enum):
    GAME_LIFT_DELETE_VPC_PEERING_AUTHORIZATION = "GameLift.DeleteVpcPeeringAuthorization"

    __str__ = str.__str__


XAmzTargetDeleteVpcPeeringAuthorizationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteVpcPeeringAuthorization | str, open_enum_validator(XAmzTargetDeleteVpcPeeringAuthorization)
]
