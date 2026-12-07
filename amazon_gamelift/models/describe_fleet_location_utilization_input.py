from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeFleetLocationUtilizationInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to request location utilization for. You can use either the fleet ID or ARN
    value."""

    location: str = Field(alias="Location")
    """The fleet location to retrieve utilization information for. Specify a location in the form of an Amazon Web
    Services Region code, such as us-west-2."""


class DescribeFleetLocationUtilizationInputDict(TypedDict):
    fleet_id: str
    location: str
