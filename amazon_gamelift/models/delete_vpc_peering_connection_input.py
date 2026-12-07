from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVpcPeeringConnectionInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet. This fleet specified must match the fleet referenced in the VPC peering
    connection record. You can use either the fleet ID or ARN value."""

    vpc_peering_connection_id: str = Field(alias="VpcPeeringConnectionId")
    """A unique identifier for a VPC peering connection."""


class DeleteVpcPeeringConnectionInputDict(TypedDict):
    fleet_id: str
    vpc_peering_connection_id: str
