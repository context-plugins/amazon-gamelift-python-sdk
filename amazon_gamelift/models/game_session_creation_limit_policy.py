from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GameSessionCreationLimitPolicy(SdkBaseModel):
    new_game_sessions_per_creator: Optional[int] = Field(default=UNSET, alias="NewGameSessionsPerCreator")
    """A policy that puts limits on the number of game sessions that a player can create within a specified span of
    time. With this policy, you can control players' ability to consume available resources. The policy evaluates when a
    player tries to create a new game session. On receiving a CreateGameSession request, Amazon GameLift Servers checks
    that the player (identified by CreatorId) has created fewer than the game session limit in the specified time
    period."""

    policy_period_in_minutes: Optional[int] = Field(default=UNSET, alias="PolicyPeriodInMinutes")
    """The time span used in evaluating the resource creation limit policy."""


class GameSessionCreationLimitPolicyDict(TypedDict):
    new_game_sessions_per_creator: NotRequired[int]
    policy_period_in_minutes: NotRequired[int]
