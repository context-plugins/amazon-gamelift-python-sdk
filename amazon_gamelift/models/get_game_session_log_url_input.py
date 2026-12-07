from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetGameSessionLogUrlInput(SdkBaseModel):
    game_session_id: str = Field(alias="GameSessionId")
    """An identifier for the game session that is unique across all regions to get logs for. The value is always a full
    ARN in the following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location
    game session - arn:aws:gamelift:::gamesession///."""


class GetGameSessionLogUrlInputDict(TypedDict):
    game_session_id: str
