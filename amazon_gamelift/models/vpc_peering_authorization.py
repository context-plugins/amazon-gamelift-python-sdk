from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class VpcPeeringAuthorization(SdkBaseModel):
    game_lift_aws_account_id: Optional[str] = Field(default=UNSET, alias="GameLiftAwsAccountId")
    """A unique identifier for the Amazon Web Services account that you use to manage your Amazon GameLift Servers
    fleet. You can find your Account ID in the Amazon Web Services Management Console under account settings."""

    peer_vpc_aws_account_id: Optional[str] = Field(default=UNSET, alias="PeerVpcAwsAccountId")
    """The authorization's peer VPC Amazon Web Services account ID."""

    peer_vpc_id: Optional[str] = Field(default=UNSET, alias="PeerVpcId")
    """A unique identifier for a VPC with resources to be accessed by your Amazon GameLift Servers fleet. The VPC must
    be in the same Region as your fleet. To look up a VPC ID, use the VPC Dashboard in the Amazon Web Services
    Management Console. Learn more about VPC peering in VPC Peering with Amazon GameLift Servers Fleets."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """Time stamp indicating when this authorization was issued. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """Time stamp indicating when this authorization expires (24 hours after issuance). Format is a number expressed in
    Unix time as milliseconds (for example "1469498468.057")."""


class VpcPeeringAuthorizationDict(TypedDict):
    game_lift_aws_account_id: NotRequired[str]
    peer_vpc_aws_account_id: NotRequired[str]
    peer_vpc_id: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    expiration_time: NotRequired[RFC3339DateTime]
