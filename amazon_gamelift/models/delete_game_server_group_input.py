from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delete_option import DeleteOptionOrStr


class DeleteGameServerGroupInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group. Use either the name or ARN value."""

    delete_option: Optional[DeleteOptionOrStr] = Field(default=UNSET, alias="DeleteOption")
    """The type of delete to perform. Options include the following: SAFE_DELETE – (default) Terminates the game server
    group and Amazon EC2 Auto Scaling group only when it has no game servers that are in UTILIZED status. FORCE_DELETE –
    Terminates the game server group, including all active game servers regardless of their utilization status, and the
    Amazon EC2 Auto Scaling group. RETAIN – Does a safe delete of the game server group but retains the Amazon EC2 Auto
    Scaling group as is."""


class DeleteGameServerGroupInputDict(TypedDict):
    game_server_group_name: str
    delete_option: NotRequired[DeleteOptionOrStr]
