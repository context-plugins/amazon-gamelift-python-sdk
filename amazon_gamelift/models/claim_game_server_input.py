from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .claim_filter_option import ClaimFilterOption, ClaimFilterOptionDict


class ClaimGameServerInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group where the game server is running. If you are not specifying a game
    server to claim, this value identifies where you want Amazon GameLift Servers FleetIQ to look for an available game
    server to claim."""

    game_server_id: Optional[str] = Field(default=UNSET, alias="GameServerId")
    """A custom string that uniquely identifies the game server to claim. If this parameter is left empty, Amazon
    GameLift Servers FleetIQ searches for an available game server in the specified game server group."""

    game_server_data: Optional[str] = Field(default=UNSET, alias="GameServerData")
    """A set of custom game server properties, formatted as a single string value. This data is passed to a game client
    or service when it requests information on game servers."""

    filter_option: Optional[ClaimFilterOption] = Field(default=UNSET, alias="FilterOption")


class ClaimGameServerInputDict(TypedDict):
    game_server_group_name: str
    game_server_id: NotRequired[str]
    game_server_data: NotRequired[str]
    filter_option: NotRequired[ClaimFilterOptionDict]
