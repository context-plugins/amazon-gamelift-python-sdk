from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_tracking_configuration import TargetTrackingConfiguration, TargetTrackingConfigurationDict


class GameServerGroupAutoScalingPolicy(SdkBaseModel):
    estimated_instance_warmup: Optional[int] = Field(default=UNSET, alias="EstimatedInstanceWarmup")
    """Length of time, in seconds, it takes for a new instance to start new game server processes and register with
    Amazon GameLift Servers FleetIQ. Specifying a warm-up time can be useful, particularly with game servers that take a
    long time to start up, because it avoids prematurely starting new instances."""

    target_tracking_configuration: TargetTrackingConfiguration = Field(alias="TargetTrackingConfiguration")


class GameServerGroupAutoScalingPolicyDict(TypedDict):
    estimated_instance_warmup: NotRequired[int]
    target_tracking_configuration: TargetTrackingConfigurationDict
