from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location_state import LocationState, LocationStateDict


class CreateFleetLocationsOutput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that was updated with new locations."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    location_states: Optional[list[LocationState]] = Field(default=UNSET, alias="LocationStates")
    """The remote locations that are being added to the fleet, and the life-cycle status of each location. For new
    locations, the status is set to NEW. During location creation, Amazon GameLift Servers updates each location's
    status as instances are deployed there and prepared for game hosting. This list does not include the fleet home
    Region or any remote locations that were already added to the fleet."""


class CreateFleetLocationsOutputDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    location_states: NotRequired[list[LocationStateDict]]
