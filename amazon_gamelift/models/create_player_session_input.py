from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePlayerSessionInput(SdkBaseModel):
    game_session_id: str = Field(alias="GameSessionId")
    """An identifier for the game session that is unique across all regions to add a player to. The value is always a
    full ARN in the following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote
    Location game session - arn:aws:gamelift:::gamesession///."""

    player_id: str = Field(alias="PlayerId")
    """A unique identifier for a player. Player IDs are developer-defined."""

    player_data: Optional[str] = Field(default=UNSET, alias="PlayerData")
    """Developer-defined information related to a player. Amazon GameLift Servers does not use this data, so it can be
    formatted as needed for use in the game."""


class CreatePlayerSessionInputDict(TypedDict):
    game_session_id: str
    player_id: str
    player_data: NotRequired[str]
