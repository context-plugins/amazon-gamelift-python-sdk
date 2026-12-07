from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePlayerSessionsInput(SdkBaseModel):
    game_session_id: str = Field(alias="GameSessionId")
    """An identifier for the game session that is unique across all regions to add players to. The value is always a
    full ARN in the following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote
    Location game session - arn:aws:gamelift:::gamesession///."""

    player_ids: list[str] = Field(alias="PlayerIds")
    """List of unique identifiers for the players to be added."""

    player_data_map: Optional[dict[str, str]] = Field(default=UNSET, alias="PlayerDataMap")
    """Map of string pairs, each specifying a player ID and a set of developer-defined information related to the
    player. Amazon GameLift Servers does not use this data, so it can be formatted as needed for use in the game. Any
    player data strings for player IDs that are not included in the PlayerIds parameter are ignored."""


class CreatePlayerSessionsInputDict(TypedDict):
    game_session_id: str
    player_ids: list[str]
    player_data_map: NotRequired[dict[str, str]]
