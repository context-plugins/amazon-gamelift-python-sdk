from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVpcPeeringAuthorizationInput(SdkBaseModel):
    game_lift_aws_account_id: str = Field(alias="GameLiftAwsAccountId")
    """A unique identifier for the Amazon Web Services account that you use to manage your Amazon GameLift Servers
    fleet. You can find your Account ID in the Amazon Web Services Management Console under account settings."""

    peer_vpc_id: str = Field(alias="PeerVpcId")
    """A unique identifier for a VPC with resources to be accessed by your Amazon GameLift Servers fleet. The VPC must
    be in the same Region as your fleet. To look up a VPC ID, use the VPC Dashboard in the Amazon Web Services
    Management Console. Learn more about VPC peering in VPC Peering with Amazon GameLift Servers Fleets."""


class DeleteVpcPeeringAuthorizationInputDict(TypedDict):
    game_lift_aws_account_id: str
    peer_vpc_id: str
