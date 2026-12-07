from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protection_policy import ProtectionPolicyOrStr
from .game_session import GameSession, GameSessionDict


class GameSessionDetail(SdkBaseModel):
    game_session: Optional[GameSession] = Field(default=UNSET, alias="GameSession")
    protection_policy: Optional[ProtectionPolicyOrStr] = Field(default=UNSET, alias="ProtectionPolicy")
    """Current status of protection for the game session. NoProtection -- The game session can be terminated during a
    scale-down event. FullProtection -- If the game session is in an ACTIVE status, it cannot be terminated during a
    scale-down event."""


class GameSessionDetailDict(TypedDict):
    game_session: NotRequired[GameSessionDict]
    protection_policy: NotRequired[ProtectionPolicyOrStr]
