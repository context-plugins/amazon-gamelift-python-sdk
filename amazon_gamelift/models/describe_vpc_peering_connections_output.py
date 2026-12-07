from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_peering_connection import VpcPeeringConnection, VpcPeeringConnectionDict


class DescribeVpcPeeringConnectionsOutput(SdkBaseModel):
    vpc_peering_connections: Optional[list[VpcPeeringConnection]] = Field(default=UNSET, alias="VpcPeeringConnections")
    """A collection of VPC peering connection records that match the request."""


class DescribeVpcPeeringConnectionsOutputDict(TypedDict):
    vpc_peering_connections: NotRequired[list[VpcPeeringConnectionDict]]
