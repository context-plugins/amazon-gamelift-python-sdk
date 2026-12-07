from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetComputeAuthTokenOutput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that the compute is registered to."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    compute_name: Optional[str] = Field(default=UNSET, alias="ComputeName")
    """The name of the compute resource that the authentication token is issued to."""

    compute_arn: Optional[str] = Field(default=UNSET, alias="ComputeArn")
    """The Amazon Resource Name (ARN) that is assigned to an Amazon GameLift Servers compute resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::compute/compute-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    auth_token: Optional[str] = Field(default=UNSET, alias="AuthToken")
    """A valid temporary authentication token."""

    expiration_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTimestamp")
    """The amount of time until the authentication token is no longer valid."""


class GetComputeAuthTokenOutputDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    compute_name: NotRequired[str]
    compute_arn: NotRequired[str]
    auth_token: NotRequired[str]
    expiration_timestamp: NotRequired[RFC3339DateTime]
