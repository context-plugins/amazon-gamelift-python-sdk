from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGameServerGroupInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group. Use either the name or ARN value."""


class DescribeGameServerGroupInputDict(TypedDict):
    game_server_group_name: str
