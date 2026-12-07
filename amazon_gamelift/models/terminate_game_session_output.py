from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_session import GameSession, GameSessionDict


class TerminateGameSessionOutput(SdkBaseModel):
    game_session: Optional[GameSession] = Field(default=UNSET, alias="GameSession")


class TerminateGameSessionOutputDict(TypedDict):
    game_session: NotRequired[GameSessionDict]
