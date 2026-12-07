from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .runtime_configuration import RuntimeConfiguration, RuntimeConfigurationDict


class UpdateRuntimeConfigurationInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to update runtime configuration for. You can use either the fleet ID or ARN
    value."""

    runtime_configuration: RuntimeConfiguration = Field(alias="RuntimeConfiguration")


class UpdateRuntimeConfigurationInputDict(TypedDict):
    fleet_id: str
    runtime_configuration: RuntimeConfigurationDict
