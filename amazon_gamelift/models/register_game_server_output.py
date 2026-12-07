from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_server import GameServer, GameServerDict


class RegisterGameServerOutput(SdkBaseModel):
    game_server: Optional[GameServer] = Field(default=UNSET, alias="GameServer")


class RegisterGameServerOutputDict(TypedDict):
    game_server: NotRequired[GameServerDict]
