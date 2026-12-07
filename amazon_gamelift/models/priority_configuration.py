from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.priority_order import PriorityOrderOrStr


class PriorityConfiguration(SdkBaseModel):
    priority_order: Optional[list[PriorityOrderOrStr]] = Field(default=UNSET, alias="PriorityOrder")
    """A custom sequence to use when prioritizing where to place new game sessions. Each priority type is listed once.
    LATENCY -- Amazon GameLift Servers prioritizes locations where the average player latency is lowest. Player latency
    data is provided in each game session placement request. COST -- Amazon GameLift Servers prioritizes queue
    destinations with the lowest current hosting costs. Cost is evaluated based on the destination's location, instance
    type, and fleet type (Spot or On-Demand). DESTINATION -- Amazon GameLift Servers prioritizes based on the list order
    of destinations in the queue con"""

    location_order: Optional[list[str]] = Field(default=UNSET, alias="LocationOrder")
    """The prioritization order to use for fleet locations, when the PriorityOrder property includes LOCATION. Locations
    can include Amazon Web Services Region codes (such as us-west-2), local zones, and custom locations (for Anywhere
    fleets). Each location must be listed only once. For details, see Amazon GameLift Servers service locations."""


class PriorityConfigurationDict(TypedDict):
    priority_order: NotRequired[list[PriorityOrderOrStr]]
    location_order: NotRequired[list[str]]
