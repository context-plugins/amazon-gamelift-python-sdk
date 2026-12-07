from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFleetPortSettingsInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to retrieve port settings for. You can use either the fleet ID or ARN value."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """A remote location to check for status of port setting updates. Use the Amazon Web Services Region code format,
    such as us-west-2."""


class DescribeFleetPortSettingsInputDict(TypedDict):
    fleet_id: str
    location: NotRequired[str]
