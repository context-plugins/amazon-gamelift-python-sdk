from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterGameServerInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group where the game server is running."""

    game_server_id: str = Field(alias="GameServerId")
    """A custom string that uniquely identifies the game server to register. Game server IDs are developer-defined and
    must be unique across all game server groups in your Amazon Web Services account."""

    instance_id: str = Field(alias="InstanceId")
    """The unique identifier for the instance where the game server is running. This ID is available in the instance
    metadata. EC2 instance IDs use a 17-character format, for example: i-1234567890abcdef0."""

    connection_info: Optional[str] = Field(default=UNSET, alias="ConnectionInfo")
    """Information that is needed to make inbound client connections to the game server. This might include the IP
    address and port, DNS name, and other information."""

    game_server_data: Optional[str] = Field(default=UNSET, alias="GameServerData")
    """A set of custom game server properties, formatted as a single string value. This data is passed to a game client
    or service when it requests information on game servers."""


class RegisterGameServerInputDict(TypedDict):
    game_server_group_name: str
    game_server_id: str
    instance_id: str
    connection_info: NotRequired[str]
    game_server_data: NotRequired[str]
