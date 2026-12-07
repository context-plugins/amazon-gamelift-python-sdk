from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeVpcPeeringAuthorizations(str, Enum):
    GAME_LIFT_DESCRIBE_VPC_PEERING_AUTHORIZATIONS = "GameLift.DescribeVpcPeeringAuthorizations"

    __str__ = str.__str__


XAmzTargetDescribeVpcPeeringAuthorizationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeVpcPeeringAuthorizations | str, open_enum_validator(XAmzTargetDescribeVpcPeeringAuthorizations)
]
