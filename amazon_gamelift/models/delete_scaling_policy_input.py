from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteScalingPolicyInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive label that is associated with a fleet's scaling policy. Policy names do not need to be unique."""

    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to be deleted. You can use either the fleet ID or ARN value."""


class DeleteScalingPolicyInputDict(TypedDict):
    name: str
    fleet_id: str
