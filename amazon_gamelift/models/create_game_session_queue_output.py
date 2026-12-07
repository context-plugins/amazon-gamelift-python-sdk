from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_session_queue import GameSessionQueue, GameSessionQueueDict


class CreateGameSessionQueueOutput(SdkBaseModel):
    game_session_queue: Optional[GameSessionQueue] = Field(default=UNSET, alias="GameSessionQueue")


class CreateGameSessionQueueOutputDict(TypedDict):
    game_session_queue: NotRequired[GameSessionQueueDict]
