from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeContainerFleetInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the container fleet to retrieve. You can use either the fleet ID or ARN value."""


class DescribeContainerFleetInputDict(TypedDict):
    fleet_id: str
