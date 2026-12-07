from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_server_group import GameServerGroup, GameServerGroupDict


class DeleteGameServerGroupOutput(SdkBaseModel):
    game_server_group: Optional[GameServerGroup] = Field(default=UNSET, alias="GameServerGroup")


class DeleteGameServerGroupOutputDict(TypedDict):
    game_server_group: NotRequired[GameServerGroupDict]
