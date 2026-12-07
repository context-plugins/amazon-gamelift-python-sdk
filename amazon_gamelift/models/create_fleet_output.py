from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_attributes import FleetAttributes, FleetAttributesDict
from .location_state import LocationState, LocationStateDict


class CreateFleetOutput(SdkBaseModel):
    fleet_attributes: Optional[FleetAttributes] = Field(default=UNSET, alias="FleetAttributes")
    location_states: Optional[list[LocationState]] = Field(default=UNSET, alias="LocationStates")
    """The fleet's locations and life-cycle status of each location. For new fleets, the status of all locations is set
    to NEW. During fleet creation, Amazon GameLift Servers updates each location status as instances are deployed there
    and prepared for game hosting. This list includes an entry for the fleet's home Region. For fleets with no remote
    locations, only one entry, representing the home Region, is returned."""


class CreateFleetOutputDict(TypedDict):
    fleet_attributes: NotRequired[FleetAttributesDict]
    location_states: NotRequired[list[LocationStateDict]]
