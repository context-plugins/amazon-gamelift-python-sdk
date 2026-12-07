from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .runtime_configuration import RuntimeConfiguration, RuntimeConfigurationDict


class UpdateRuntimeConfigurationOutput(SdkBaseModel):
    runtime_configuration: Optional[RuntimeConfiguration] = Field(default=UNSET, alias="RuntimeConfiguration")


class UpdateRuntimeConfigurationOutputDict(TypedDict):
    runtime_configuration: NotRequired[RuntimeConfigurationDict]
