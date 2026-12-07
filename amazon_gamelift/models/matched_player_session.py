from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MatchedPlayerSession(SdkBaseModel):
    player_id: Optional[str] = Field(default=UNSET, alias="PlayerId")
    """A unique identifier for a player"""

    player_session_id: Optional[str] = Field(default=UNSET, alias="PlayerSessionId")
    """A unique identifier for a player session. PlayerSessionId will only be populated for player sessions that are in
    ACTIVE or RESERVED status when the ticket is completed."""


class MatchedPlayerSessionDict(TypedDict):
    player_id: NotRequired[str]
    player_session_id: NotRequired[str]
