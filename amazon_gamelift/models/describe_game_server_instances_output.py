from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_server_instance import GameServerInstance, GameServerInstanceDict


class DescribeGameServerInstancesOutput(SdkBaseModel):
    game_server_instances: Optional[list[GameServerInstance]] = Field(default=UNSET, alias="GameServerInstances")
    """The collection of requested game server instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeGameServerInstancesOutputDict(TypedDict):
    game_server_instances: NotRequired[list[GameServerInstanceDict]]
    next_token: NotRequired[str]
