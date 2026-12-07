from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_server import GameServer, GameServerDict


class ListGameServersOutput(SdkBaseModel):
    game_servers: Optional[list[GameServer]] = Field(default=UNSET, alias="GameServers")
    """A collection of game server objects that match the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListGameServersOutputDict(TypedDict):
    game_servers: NotRequired[list[GameServerDict]]
    next_token: NotRequired[str]
