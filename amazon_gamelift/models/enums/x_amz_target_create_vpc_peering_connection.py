from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateVpcPeeringConnection(str, Enum):
    GAME_LIFT_CREATE_VPC_PEERING_CONNECTION = "GameLift.CreateVpcPeeringConnection"

    __str__ = str.__str__


XAmzTargetCreateVpcPeeringConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateVpcPeeringConnection | str, open_enum_validator(XAmzTargetCreateVpcPeeringConnection)
]
