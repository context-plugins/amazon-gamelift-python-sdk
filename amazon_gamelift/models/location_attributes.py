from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stopped_action import StoppedActionOrStr
from .enums.update_status import UpdateStatusOrStr
from .location_state import LocationState, LocationStateDict


class LocationAttributes(SdkBaseModel):
    location_state: Optional[LocationState] = Field(default=UNSET, alias="LocationState")
    stopped_actions: Optional[list[StoppedActionOrStr]] = Field(default=UNSET, alias="StoppedActions")
    """A list of fleet actions that have been suspended in the fleet location."""

    update_status: Optional[UpdateStatusOrStr] = Field(default=UNSET, alias="UpdateStatus")
    """The status of fleet activity updates to the location. The status PENDING_UPDATE indicates that StopFleetActions
    or StartFleetActions has been requested but the update has not yet been completed for the location."""


class LocationAttributesDict(TypedDict):
    location_state: NotRequired[LocationStateDict]
    stopped_actions: NotRequired[list[StoppedActionOrStr]]
    update_status: NotRequired[UpdateStatusOrStr]
