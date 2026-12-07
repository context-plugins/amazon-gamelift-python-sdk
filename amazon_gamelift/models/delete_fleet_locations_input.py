from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFleetLocationsInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to delete locations for. You can use either the fleet ID or ARN value."""

    locations: list[str] = Field(alias="Locations")
    """The list of fleet locations to delete. Specify locations in the form of an Amazon Web Services Region code, such
    as us-west-2."""


class DeleteFleetLocationsInputDict(TypedDict):
    fleet_id: str
    locations: list[str]
