from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class StopFleetActionsInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to stop actions on. You can use either the fleet ID or ARN value."""

    actions: list[ActionOrStr] = Field(alias="Actions")
    """List of actions to suspend on the fleet."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The fleet location to stop fleet actions for. Specify a location in the form of an Amazon Web Services Region
    code, such as us-west-2."""


class StopFleetActionsInputDict(TypedDict):
    fleet_id: str
    actions: list[ActionOrStr]
    location: NotRequired[str]
