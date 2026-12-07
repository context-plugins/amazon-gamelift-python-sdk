from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeVpcPeeringConnections(str, Enum):
    GAME_LIFT_DESCRIBE_VPC_PEERING_CONNECTIONS = "GameLift.DescribeVpcPeeringConnections"

    __str__ = str.__str__


XAmzTargetDescribeVpcPeeringConnectionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeVpcPeeringConnections | str, open_enum_validator(XAmzTargetDescribeVpcPeeringConnections)
]
