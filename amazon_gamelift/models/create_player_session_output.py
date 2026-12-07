from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .player_session import PlayerSession, PlayerSessionDict


class CreatePlayerSessionOutput(SdkBaseModel):
    player_session: Optional[PlayerSession] = Field(default=UNSET, alias="PlayerSession")


class CreatePlayerSessionOutputDict(TypedDict):
    player_session: NotRequired[PlayerSessionDict]
