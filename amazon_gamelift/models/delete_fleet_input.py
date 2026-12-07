from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFleetInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to be deleted. You can use either the fleet ID or ARN value."""


class DeleteFleetInputDict(TypedDict):
    fleet_id: str
