from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_session_queue import GameSessionQueue, GameSessionQueueDict


class DescribeGameSessionQueuesOutput(SdkBaseModel):
    game_session_queues: Optional[list[GameSessionQueue]] = Field(default=UNSET, alias="GameSessionQueues")
    """A collection of objects that describe the requested game session queues."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeGameSessionQueuesOutputDict(TypedDict):
    game_session_queues: NotRequired[list[GameSessionQueueDict]]
    next_token: NotRequired[str]
