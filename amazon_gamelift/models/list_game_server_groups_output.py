from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_server_group import GameServerGroup, GameServerGroupDict


class ListGameServerGroupsOutput(SdkBaseModel):
    game_server_groups: Optional[list[GameServerGroup]] = Field(default=UNSET, alias="GameServerGroups")
    """The game server groups' game server groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class ListGameServerGroupsOutputDict(TypedDict):
    game_server_groups: NotRequired[list[GameServerGroupDict]]
    next_token: NotRequired[str]
