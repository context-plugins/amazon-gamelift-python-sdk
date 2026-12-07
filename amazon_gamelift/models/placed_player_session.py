from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlacedPlayerSession(SdkBaseModel):
    player_id: Optional[str] = Field(default=UNSET, alias="PlayerId")
    """A unique identifier for a player that is associated with this player session."""

    player_session_id: Optional[str] = Field(default=UNSET, alias="PlayerSessionId")
    """A unique identifier for a player session."""


class PlacedPlayerSessionDict(TypedDict):
    player_id: NotRequired[str]
    player_session_id: NotRequired[str]
