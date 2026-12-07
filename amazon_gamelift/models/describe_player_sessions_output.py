from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .player_session import PlayerSession, PlayerSessionDict


class DescribePlayerSessionsOutput(SdkBaseModel):
    player_sessions: Optional[list[PlayerSession]] = Field(default=UNSET, alias="PlayerSessions")
    """A collection of objects containing properties for each player session that matches the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribePlayerSessionsOutputDict(TypedDict):
    player_sessions: NotRequired[list[PlayerSessionDict]]
    next_token: NotRequired[str]
