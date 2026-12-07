from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.claim_status import ClaimStatusOrStr
from .enums.utilization_status import UtilizationStatusOrStr


class GameServer(SdkBaseModel):
    game_server_group_name: Optional[str] = Field(default=UNSET, alias="GameServerGroupName")
    """A unique identifier for the game server group where the game server is running."""

    game_server_group_arn: Optional[str] = Field(default=UNSET, alias="GameServerGroupArn")
    """The ARN identifier for the game server group where the game server is located."""

    game_server_id: Optional[str] = Field(default=UNSET, alias="GameServerId")
    """A custom string that uniquely identifies the game server. Game server IDs are developer-defined and are unique
    across all game server groups in an Amazon Web Services account."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The unique identifier for the instance where the game server is running. This ID is available in the instance
    metadata. EC2 instance IDs use a 17-character format, for example: i-1234567890abcdef0."""

    connection_info: Optional[str] = Field(default=UNSET, alias="ConnectionInfo")
    """The port and IP address that must be used to establish a client connection to the game server."""

    game_server_data: Optional[str] = Field(default=UNSET, alias="GameServerData")
    """A set of custom game server properties, formatted as a single string value. This data is passed to a game client
    or service when it requests information on game servers."""

    claim_status: Optional[ClaimStatusOrStr] = Field(default=UNSET, alias="ClaimStatus")
    """Indicates when an available game server has been reserved for gameplay but has not yet started hosting a game.
    Once it is claimed, the game server remains in CLAIMED status for a maximum of one minute. During this time, game
    clients connect to the game server to start the game and trigger the game server to update its utilization status.
    After one minute, the game server claim status reverts to null."""

    utilization_status: Optional[UtilizationStatusOrStr] = Field(default=UNSET, alias="UtilizationStatus")
    """Indicates whether the game server is currently available for new games or is busy. Possible statuses include:
    AVAILABLE - The game server is available to be claimed. A game server that has been claimed remains in this status
    until it reports game hosting activity. UTILIZED - The game server is currently hosting a game session with
    players."""

    registration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RegistrationTime")
    """Timestamp that indicates when the game server registered. The format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    last_claim_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastClaimTime")
    """Timestamp that indicates the last time the game server was claimed. The format is a number expressed in Unix time
    as milliseconds (for example "1469498468.057"). This value is used to calculate when a claimed game server's status
    should revert to null."""

    last_health_check_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastHealthCheckTime")
    """Timestamp that indicates the last time the game server was updated with health status. The format is a number
    expressed in Unix time as milliseconds (for example "1469498468.057"). After game server registration, this property
    is only changed when a game server update specifies a health check value."""


class GameServerDict(TypedDict):
    game_server_group_name: NotRequired[str]
    game_server_group_arn: NotRequired[str]
    game_server_id: NotRequired[str]
    instance_id: NotRequired[str]
    connection_info: NotRequired[str]
    game_server_data: NotRequired[str]
    claim_status: NotRequired[ClaimStatusOrStr]
    utilization_status: NotRequired[UtilizationStatusOrStr]
    registration_time: NotRequired[RFC3339DateTime]
    last_claim_time: NotRequired[RFC3339DateTime]
    last_health_check_time: NotRequired[RFC3339DateTime]
