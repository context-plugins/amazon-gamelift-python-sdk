from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_session import GameSession, GameSessionDict


class CreateGameSessionOutput(SdkBaseModel):
    game_session: Optional[GameSession] = Field(default=UNSET, alias="GameSession")


class CreateGameSessionOutputDict(TypedDict):
    game_session: NotRequired[GameSessionDict]
