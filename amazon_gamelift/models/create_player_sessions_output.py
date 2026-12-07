from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .player_session import PlayerSession, PlayerSessionDict


class CreatePlayerSessionsOutput(SdkBaseModel):
    player_sessions: Optional[list[PlayerSession]] = Field(default=UNSET, alias="PlayerSessions")
    """A collection of player session objects created for the added players."""


class CreatePlayerSessionsOutputDict(TypedDict):
    player_sessions: NotRequired[list[PlayerSessionDict]]
