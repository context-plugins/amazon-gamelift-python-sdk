from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.impairment_strategy import ImpairmentStrategyOrStr
from .enums.protection_strategy import ProtectionStrategyOrStr


class DeploymentConfiguration(SdkBaseModel):
    protection_strategy: Optional[ProtectionStrategyOrStr] = Field(default=UNSET, alias="ProtectionStrategy")
    """Determines how fleet deployment activity affects active game sessions on the fleet. A protected game session
    can't be terminated while it's active; a fleet sets the default protection for its new game sessions with
    NewGameSessionProtectionPolicy. WITH_PROTECTION -- The deployment honors game session protection, and delays actions
    that would interrupt a protected active game session until the game session ends. IGNORE_PROTECTION -- The
    deployment replaces containers regardless of game session activity, including active game sessions. This option is
    useful during development and testing. This se"""

    minimum_healthy_percentage: Optional[int] = Field(default=UNSET, alias="MinimumHealthyPercentage")
    """Sets the minimum percentage of the fleet's game server container groups to keep healthy during deployment
    activity. A low value favors deployment speed; a high value favors game server availability. For example, if the
    fleet runs 20 game server container groups and this value is 75, Amazon GameLift Servers keeps at least 15 of them
    healthy, so it replaces no more than 5 at a time. Default value: 75"""

    impairment_strategy: Optional[ImpairmentStrategyOrStr] = Field(default=UNSET, alias="ImpairmentStrategy")
    """Determines what actions to take if a deployment fails validation. If the fleet is multi-location, this strategy
    applies across all fleet locations. ROLLBACK -- Returns all of the fleet's containers to the last successful
    deployment. MAINTAIN -- Keeps the containers that failed validation in place so that you can inspect them, and
    returns all other containers to the last successful deployment. Use this option when you're deploying a container
    image that you want to be able to debug on failure. Default value: MAINTAIN"""


class DeploymentConfigurationDict(TypedDict):
    protection_strategy: NotRequired[ProtectionStrategyOrStr]
    minimum_healthy_percentage: NotRequired[int]
    impairment_strategy: NotRequired[ImpairmentStrategyOrStr]
