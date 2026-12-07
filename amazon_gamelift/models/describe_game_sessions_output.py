from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_session import GameSession, GameSessionDict


class DescribeGameSessionsOutput(SdkBaseModel):
    game_sessions: Optional[list[GameSession]] = Field(default=UNSET, alias="GameSessions")
    """A collection of properties for each game session that matches the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeGameSessionsOutputDict(TypedDict):
    game_sessions: NotRequired[list[GameSessionDict]]
    next_token: NotRequired[str]
