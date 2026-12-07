from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.zero_capacity_strategy import ZeroCapacityStrategyOrStr


class ManagedCapacityConfiguration(SdkBaseModel):
    zero_capacity_strategy: Optional[ZeroCapacityStrategyOrStr] = Field(default=UNSET, alias="ZeroCapacityStrategy")
    """The strategy Amazon GameLift Servers will use to automatically scale your capacity to and from zero instances in
    response to game session activity. Game session activity refers to any active running sessions or game session
    requests. Possible ZeroCapacityStrategy types include: MANUAL -- (default value) Amazon GameLift Servers will not
    update capacity to and from zero on your behalf. SCALE_TO_AND_FROM_ZERO -- Amazon GameLift Servers will
    automatically scale out MinSize and DesiredInstances from 0 to 1 in response to a game session request, and will
    scale in MinSize and DesiredInstances to 0 af"""

    scale_in_after_inactivity_minutes: Optional[int] = Field(default=UNSET, alias="ScaleInAfterInactivityMinutes")
    """Length of time, in minutes, that Amazon GameLift Servers will wait before scaling in your MinSize and
    DesiredInstances to 0 after a period with no game session activity. Default: 30 minutes."""


class ManagedCapacityConfigurationDict(TypedDict):
    zero_capacity_strategy: NotRequired[ZeroCapacityStrategyOrStr]
    scale_in_after_inactivity_minutes: NotRequired[int]
