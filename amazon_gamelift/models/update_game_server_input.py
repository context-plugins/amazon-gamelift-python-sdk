from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.health_check import HealthCheckOrStr
from .enums.utilization_status_update_game_server_input import UtilizationStatusUpdateGameServerInputOrStr


class UpdateGameServerInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group where the game server is running."""

    game_server_id: str = Field(alias="GameServerId")
    """A custom string that uniquely identifies the game server to update."""

    game_server_data: Optional[str] = Field(default=UNSET, alias="GameServerData")
    """A set of custom game server properties, formatted as a single string value. This data is passed to a game client
    or service when it requests information on game servers."""

    utilization_status: Optional[UtilizationStatusUpdateGameServerInputOrStr] = Field(
        default=UNSET, alias="UtilizationStatus"
    )
    """Indicates if the game server is available or is currently hosting gameplay. You can update a game server status
    from AVAILABLE to UTILIZED, but you can't change the status from UTILIZED to AVAILABLE."""

    health_check: Optional[HealthCheckOrStr] = Field(default=UNSET, alias="HealthCheck")
    """Indicates health status of the game server. A request that includes this parameter updates the game server's
    LastHealthCheckTime timestamp."""


class UpdateGameServerInputDict(TypedDict):
    game_server_group_name: str
    game_server_id: str
    game_server_data: NotRequired[str]
    utilization_status: NotRequired[UtilizationStatusUpdateGameServerInputOrStr]
    health_check: NotRequired[HealthCheckOrStr]
