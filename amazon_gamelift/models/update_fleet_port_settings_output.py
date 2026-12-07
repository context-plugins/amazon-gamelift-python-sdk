from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateFleetPortSettingsOutput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that was updated."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""


class UpdateFleetPortSettingsOutputDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
