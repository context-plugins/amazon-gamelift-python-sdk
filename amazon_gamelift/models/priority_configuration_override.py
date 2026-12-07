from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.placement_fallback_strategy import PlacementFallbackStrategyOrStr


class PriorityConfigurationOverride(SdkBaseModel):
    placement_fallback_strategy: Optional[PlacementFallbackStrategyOrStr] = Field(
        default=UNSET, alias="PlacementFallbackStrategy"
    )
    """Instructions for how to proceed if placement fails in every location on the priority override list. Valid
    strategies include: DEFAULT_AFTER_SINGLE_PASS -- After attempting to place a new game session in every location on
    the priority override list, try to place a game session in queue's other locations. This is the default behavior.
    NONE -- Limit placements to locations on the priority override list only."""

    location_order: list[str] = Field(alias="LocationOrder")
    """A prioritized list of hosting locations. The list can include Amazon Web Services Regions (such as us-west-2),
    local zones, and custom locations (for Anywhere fleets). Each location must be listed only once. For details, see
    Amazon GameLift Servers service locations."""


class PriorityConfigurationOverrideDict(TypedDict):
    placement_fallback_strategy: NotRequired[PlacementFallbackStrategyOrStr]
    location_order: list[str]
