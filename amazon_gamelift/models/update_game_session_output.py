from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_session import GameSession, GameSessionDict


class UpdateGameSessionOutput(SdkBaseModel):
    game_session: Optional[GameSession] = Field(default=UNSET, alias="GameSession")


class UpdateGameSessionOutputDict(TypedDict):
    game_session: NotRequired[GameSessionDict]
