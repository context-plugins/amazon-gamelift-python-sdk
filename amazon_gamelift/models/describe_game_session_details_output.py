from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_session_detail import GameSessionDetail, GameSessionDetailDict


class DescribeGameSessionDetailsOutput(SdkBaseModel):
    game_session_details: Optional[list[GameSessionDetail]] = Field(default=UNSET, alias="GameSessionDetails")
    """A collection of properties for each game session that matches the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeGameSessionDetailsOutputDict(TypedDict):
    game_session_details: NotRequired[list[GameSessionDetailDict]]
    next_token: NotRequired[str]
