from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeRuntimeConfigurationInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to get the runtime configuration for. You can use either the fleet ID or ARN
    value."""


class DescribeRuntimeConfigurationInputDict(TypedDict):
    fleet_id: str
