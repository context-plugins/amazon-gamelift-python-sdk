from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlayerLatency(SdkBaseModel):
    player_id: Optional[str] = Field(default=UNSET, alias="PlayerId")
    """A unique identifier for a player associated with the latency data."""

    region_identifier: Optional[str] = Field(default=UNSET, alias="RegionIdentifier")
    """Name of the Region or custom location that is associated with the latency value. For Amazon GameLift Servers
    Anywhere fleets, use the custom location name."""

    latency_in_milliseconds: Optional[float] = Field(default=UNSET, alias="LatencyInMilliseconds")
    """Amount of time that represents the time lag experienced by the player when connected to the specified Region."""


class PlayerLatencyDict(TypedDict):
    player_id: NotRequired[str]
    region_identifier: NotRequired[str]
    latency_in_milliseconds: NotRequired[float]
