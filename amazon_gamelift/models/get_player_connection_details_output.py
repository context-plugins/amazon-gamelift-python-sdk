from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .player_connection_detail import PlayerConnectionDetail, PlayerConnectionDetailDict


class GetPlayerConnectionDetailsOutput(SdkBaseModel):
    game_session_id: Optional[str] = Field(default=UNSET, alias="GameSessionId")
    """An identifier for the game session that is unique across all regions for which the player connection details were
    retrieved. The value is always a full ARN in the following format: For Home Region game session -
    arn:aws:gamelift:::gamesession//. For Remote Location game session - arn:aws:gamelift:::gamesession///."""

    player_connection_details: Optional[list[PlayerConnectionDetail]] = Field(
        default=UNSET, alias="PlayerConnectionDetails"
    )
    """A collection of player connection detail objects, one for each requested player."""


class GetPlayerConnectionDetailsOutputDict(TypedDict):
    game_session_id: NotRequired[str]
    player_connection_details: NotRequired[list[PlayerConnectionDetailDict]]
