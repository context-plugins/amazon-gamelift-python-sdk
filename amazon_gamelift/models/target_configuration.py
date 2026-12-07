from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TargetConfiguration(SdkBaseModel):
    target_value: float = Field(alias="TargetValue")
    """Desired value to use with a target-based scaling policy. The value must be relevant for whatever metric the
    scaling policy is using. For example, in a policy using the metric PercentAvailableGameSessions, the target value
    should be the preferred size of the fleet's buffer (the percent of capacity that should be idle and ready for new
    game sessions)."""


class TargetConfigurationDict(TypedDict):
    target_value: float
