from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .location_configuration import LocationConfiguration, LocationConfigurationDict


class CreateFleetLocationsInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to add locations to. You can use either the fleet ID or ARN value."""

    locations: list[LocationConfiguration] = Field(alias="Locations")
    """A list of locations to deploy additional instances to and manage as part of the fleet. You can add any Amazon
    GameLift Servers-supported Amazon Web Services Region as a remote location, in the form of an Amazon Web Services
    Region code such as us-west-2."""


class CreateFleetLocationsInputDict(TypedDict):
    fleet_id: str
    locations: list[LocationConfigurationDict]
