from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteVpcPeeringConnection(str, Enum):
    GAME_LIFT_DELETE_VPC_PEERING_CONNECTION = "GameLift.DeleteVpcPeeringConnection"

    __str__ = str.__str__


XAmzTargetDeleteVpcPeeringConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteVpcPeeringConnection | str, open_enum_validator(XAmzTargetDeleteVpcPeeringConnection)
]
