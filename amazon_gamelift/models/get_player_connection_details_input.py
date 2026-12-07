from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPlayerConnectionDetailsInput(SdkBaseModel):
    game_session_id: str = Field(alias="GameSessionId")
    """An identifier for the game session that is unique across all regions for which to retrieve player connection
    details. The value is always a full ARN in the following format: For Home Region game session -
    arn:aws:gamelift:::gamesession//. For Remote Location game session - arn:aws:gamelift:::gamesession///."""

    player_ids: list[str] = Field(alias="PlayerIds")
    """List of unique identifiers for players. Connection details are returned for each player in this list."""


class GetPlayerConnectionDetailsInputDict(TypedDict):
    game_session_id: str
    player_ids: list[str]
