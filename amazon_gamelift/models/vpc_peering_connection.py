from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_peering_connection_status import VpcPeeringConnectionStatus, VpcPeeringConnectionStatusDict


class VpcPeeringConnection(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet. This ID determines the ID of the Amazon GameLift Servers VPC for your
    fleet."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) associated with the GameLift fleet resource for this connection."""

    ip_v4_cidr_block: Optional[str] = Field(default=UNSET, alias="IpV4CidrBlock")
    """CIDR block of IPv4 addresses assigned to the VPC peering connection for the GameLift VPC. The peered VPC also has
    an IPv4 CIDR block associated with it; these blocks cannot overlap or the peering connection cannot be created."""

    vpc_peering_connection_id: Optional[str] = Field(default=UNSET, alias="VpcPeeringConnectionId")
    """A unique identifier that is automatically assigned to the connection record. This ID is referenced in VPC peering
    connection events, and is used when deleting a connection."""

    status: Optional[VpcPeeringConnectionStatus] = Field(default=UNSET, alias="Status")
    peer_vpc_id: Optional[str] = Field(default=UNSET, alias="PeerVpcId")
    """A unique identifier for a VPC with resources to be accessed by your Amazon GameLift Servers fleet. The VPC must
    be in the same Region as your fleet. To look up a VPC ID, use the VPC Dashboard in the Amazon Web Services
    Management Console. Learn more about VPC peering in VPC Peering with Amazon GameLift Servers Fleets."""

    game_lift_vpc_id: Optional[str] = Field(default=UNSET, alias="GameLiftVpcId")
    """A unique identifier for the VPC that contains the Amazon GameLift Servers fleet for this connection. This VPC is
    managed by Amazon GameLift Servers and does not appear in your Amazon Web Services account."""


class VpcPeeringConnectionDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    ip_v4_cidr_block: NotRequired[str]
    vpc_peering_connection_id: NotRequired[str]
    status: NotRequired[VpcPeeringConnectionStatusDict]
    peer_vpc_id: NotRequired[str]
    game_lift_vpc_id: NotRequired[str]
