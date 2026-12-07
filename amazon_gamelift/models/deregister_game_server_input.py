from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterGameServerInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group where the game server is running."""

    game_server_id: str = Field(alias="GameServerId")
    """A custom string that uniquely identifies the game server to deregister."""


class DeregisterGameServerInputDict(TypedDict):
    game_server_group_name: str
    game_server_id: str
