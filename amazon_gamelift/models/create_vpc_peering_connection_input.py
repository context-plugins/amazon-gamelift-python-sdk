from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateVpcPeeringConnectionInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet. You can use either the fleet ID or ARN value. This tells Amazon GameLift
    Servers which GameLift VPC to peer with."""

    peer_vpc_aws_account_id: str = Field(alias="PeerVpcAwsAccountId")
    """A unique identifier for the Amazon Web Services account with the VPC that you want to peer your Amazon GameLift
    Servers fleet with. You can find your Account ID in the Amazon Web Services Management Console under account
    settings."""

    peer_vpc_id: str = Field(alias="PeerVpcId")
    """A unique identifier for a VPC with resources to be accessed by your Amazon GameLift Servers fleet. The VPC must
    be in the same Region as your fleet. To look up a VPC ID, use the VPC Dashboard in the Amazon Web Services
    Management Console. Learn more about VPC peering in VPC Peering with Amazon GameLift Servers Fleets."""


class CreateVpcPeeringConnectionInputDict(TypedDict):
    fleet_id: str
    peer_vpc_aws_account_id: str
    peer_vpc_id: str
