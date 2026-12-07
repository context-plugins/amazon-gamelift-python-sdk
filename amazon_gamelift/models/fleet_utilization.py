from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FleetUtilization(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet associated with the location."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    active_server_process_count: Optional[int] = Field(default=UNSET, alias="ActiveServerProcessCount")
    """The number of server processes in ACTIVE status that are currently running across all instances in the fleet
    location."""

    active_game_session_count: Optional[int] = Field(default=UNSET, alias="ActiveGameSessionCount")
    """The number of active game sessions that are currently being hosted across all instances in the fleet location."""

    current_player_session_count: Optional[int] = Field(default=UNSET, alias="CurrentPlayerSessionCount")
    """The number of active player sessions that are currently being hosted across all instances in the fleet
    location."""

    maximum_player_session_count: Optional[int] = Field(default=UNSET, alias="MaximumPlayerSessionCount")
    """The maximum number of players allowed across all game sessions that are currently being hosted across all
    instances in the fleet location."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The fleet location for the fleet utilization information, expressed as an Amazon Web Services Region code, such
    as us-west-2."""


class FleetUtilizationDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    active_server_process_count: NotRequired[int]
    active_game_session_count: NotRequired[int]
    current_player_session_count: NotRequired[int]
    maximum_player_session_count: NotRequired[int]
    location: NotRequired[str]
