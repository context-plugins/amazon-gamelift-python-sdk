from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeVpcPeeringConnectionsInput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet. You can use either the fleet ID or ARN value."""


class DescribeVpcPeeringConnectionsInputDict(TypedDict):
    fleet_id: NotRequired[str]
