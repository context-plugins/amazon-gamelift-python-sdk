from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_status_game_server_instance import InstanceStatusGameServerInstanceOrStr


class GameServerInstance(SdkBaseModel):
    game_server_group_name: Optional[str] = Field(default=UNSET, alias="GameServerGroupName")
    """A developer-defined identifier for the game server group that includes the game server instance. The name is
    unique for each Region in each Amazon Web Services account."""

    game_server_group_arn: Optional[str] = Field(default=UNSET, alias="GameServerGroupArn")
    """A generated unique identifier for the game server group that includes the game server instance."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The unique identifier for the instance where the game server is running. This ID is available in the instance
    metadata. EC2 instance IDs use a 17-character format, for example: i-1234567890abcdef0."""

    instance_status: Optional[InstanceStatusGameServerInstanceOrStr] = Field(default=UNSET, alias="InstanceStatus")
    """Current status of the game server instance"""


class GameServerInstanceDict(TypedDict):
    game_server_group_name: NotRequired[str]
    game_server_group_arn: NotRequired[str]
    instance_id: NotRequired[str]
    instance_status: NotRequired[InstanceStatusGameServerInstanceOrStr]
