from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.suspend_action import SuspendActionOrStr


class SuspendGameServerGroupInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group. Use either the name or ARN value."""

    suspend_actions: list[SuspendActionOrStr] = Field(alias="SuspendActions")
    """The activity to suspend for this game server group."""


class SuspendGameServerGroupInputDict(TypedDict):
    game_server_group_name: str
    suspend_actions: list[SuspendActionOrStr]
