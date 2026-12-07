from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TargetTrackingConfiguration(SdkBaseModel):
    target_value: float = Field(alias="TargetValue")
    """Desired value to use with a game server group target-based scaling policy."""


class TargetTrackingConfigurationDict(TypedDict):
    target_value: float
